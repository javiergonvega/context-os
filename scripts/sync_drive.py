import argparse
import base64
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MAX_BYTES = 100 * 1024
DRIVE_SCOPE = "https://www.googleapis.com/auth/drive"
SHA256_DER_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")

SECRET_PATTERNS = [
    ("Clave privada PEM", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("API key OpenAI/Sk", re.compile(r"\b(?:sk-proj-|sk-)[A-Za-z0-9_-]{20,}\b")),
    ("API key Google", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Token GitHub", re.compile(r"\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b")),
    ("Clave AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Token Slack", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("Token Bot Telegram", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b")),
    ("Asignacion de secreto", re.compile(r"(?i)\b(?:api_key|secret_key|access_token|private_key_id)\s*[:=]\s*['\"]?[A-Za-z0-9/+=_-]{16,}")),
]


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def read_tlv(data: bytes, pos: int):
    tag = data[pos]
    pos += 1
    length = data[pos]
    pos += 1
    if length & 0x80:
        nbytes = length & 0x7F
        length = int.from_bytes(data[pos : pos + nbytes], "big")
        pos += nbytes
    return tag, data[pos : pos + length], pos + length


def parse_rsa_private_key(pem: str):
    lines = [ln.strip() for ln in pem.strip().splitlines() if ln.strip() and not ln.startswith("-----")]
    der = base64.b64decode("".join(lines))
    tag, seq, _ = read_tlv(der, 0)
    if tag != 0x30:
        raise ValueError("Clave privada PEM con formato ASN.1 no esperado.")
    pos = 0
    _, _, pos = read_tlv(seq, pos)
    t2, v2, pos = read_tlv(seq, pos)
    if t2 == 0x30:
        t3, pkcs1_der, _ = read_tlv(seq, pos)
        if t3 != 0x04:
            raise ValueError("No se encontro OCTET STRING PKCS#1 dentro de PKCS#8.")
        t_in, seq, _ = read_tlv(pkcs1_der, 0)
        if t_in != 0x30:
            raise ValueError("Estructura PKCS#1 interna invalida.")
        pos = 0
        _, _, pos = read_tlv(seq, pos)
        _, n_bytes, pos = read_tlv(seq, pos)
        _, _, pos = read_tlv(seq, pos)
        _, d_bytes, pos = read_tlv(seq, pos)
    else:
        n_bytes = v2
        _, _, pos = read_tlv(seq, pos)
        _, d_bytes, pos = read_tlv(seq, pos)
    return int.from_bytes(n_bytes, "big"), int.from_bytes(d_bytes, "big")


def get_access_token(sa_json_path: Path) -> str:
    sa = json.loads(sa_json_path.read_text(encoding="utf-8-sig"))
    token_uri = sa.get("token_uri", "https://oauth2.googleapis.com/token")
    now = int(time.time())
    header = b64url(json.dumps({"alg": "RS256", "typ": "JWT"}, separators=(",", ":")).encode("utf-8"))
    claims = b64url(json.dumps({
        "iss": sa["client_email"],
        "scope": DRIVE_SCOPE,
        "aud": token_uri,
        "iat": now,
        "exp": now + 3600,
    }, separators=(",", ":")).encode("utf-8"))

    signing_input = f"{header}.{claims}".encode("ascii")
    n, d = parse_rsa_private_key(sa["private_key"])
    k = (n.bit_length() + 7) // 8
    t = SHA256_DER_PREFIX + hashlib.sha256(signing_input).digest()
    em = b"\x00\x01" + (b"\xff" * (k - len(t) - 3)) + b"\x00" + t
    sig = pow(int.from_bytes(em, "big"), d, n).to_bytes(k, "big")
    assertion = f"{header}.{claims}.{b64url(sig)}"

    body = urllib.parse.urlencode({
        "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
        "assertion": assertion,
    }).encode("utf-8")
    req = urllib.request.Request(token_uri, data=body, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))["access_token"]


def load_env(env_path: Path) -> dict:
    env = {}
    for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def api_request(token: str, url: str, method: str = "GET", data: bytes = None, content_type: str = None):
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    if content_type:
        req.add_header("Content-Type", content_type)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            return json.loads(raw.decode("utf-8")) if raw else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} en {method} {url}: {detail}") from None


def list_drive_items(token: str, drive_id: str) -> dict:
    items = []
    page_token = None
    while True:
        params = {
            "corpora": "drive",
            "driveId": drive_id,
            "includeItemsFromAllDrives": "true",
            "supportsAllDrives": "true",
            "q": "trashed = false",
            "pageSize": "1000",
            "fields": "nextPageToken,files(id,name,mimeType,parents,md5Checksum)",
        }
        if page_token:
            params["pageToken"] = page_token
        url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode(params)
        res = api_request(token, url)
        items.extend(res.get("files", []))
        page_token = res.get("nextPageToken")
        if not page_token:
            break

    by_id = {it["id"]: it for it in items}
    by_path = {}
    for it in items:
        parts = [it["name"]]
        cur = it
        seen = set()
        valid = False
        while cur.get("parents"):
            pid = cur["parents"][0]
            if pid == drive_id:
                valid = True
                break
            if pid in seen or pid not in by_id:
                break
            seen.add(pid)
            cur = by_id[pid]
            parts.append(cur["name"])
        if valid:
            rel = "/".join(reversed(parts))
            by_path[rel] = it
    return by_path


def create_folder(token: str, name: str, parent_id: str) -> str:
    url = "https://www.googleapis.com/drive/v3/files?supportsAllDrives=true&fields=id"
    payload = json.dumps({
        "name": name,
        "mimeType": "application/vnd.google-apps.folder",
        "parents": [parent_id],
    }).encode("utf-8")
    return api_request(token, url, method="POST", data=payload, content_type="application/json; charset=UTF-8")["id"]


def upload_new_file(token: str, name: str, parent_id: str, content: bytes):
    boundary = "b1_sync_boundary_9f3c2a"
    meta = json.dumps({"name": name, "parents": [parent_id], "mimeType": "text/markdown"}, ensure_ascii=False).encode("utf-8")
    body = (
        f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n".encode("utf-8")
        + meta
        + f"\r\n--{boundary}\r\nContent-Type: text/markdown; charset=UTF-8\r\n\r\n".encode("utf-8")
        + content
        + f"\r\n--{boundary}--\r\n".encode("utf-8")
    )
    url = "https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&supportsAllDrives=true&fields=id"
    api_request(token, url, method="POST", data=body, content_type=f"multipart/related; boundary={boundary}")


def update_file(token: str, file_id: str, content: bytes):
    url = f"https://www.googleapis.com/upload/drive/v3/files/{file_id}?uploadType=media&supportsAllDrives=true&fields=id"
    api_request(token, url, method="PATCH", data=content, content_type="text/markdown; charset=UTF-8")


def validate_allowlist(repo_root: Path, allowlist_path: Path):
    entries = []
    errors = []
    root_resolved = repo_root.resolve()
    for idx, raw in enumerate(allowlist_path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        rel = line.replace("\\", "/").lstrip("./")
        if rel.startswith("archivo_frio/") or rel.startswith(".git/") or ".." in rel.split("/"):
            errors.append(f"L{idx} ({rel}): ruta prohibida.")
            continue
        if not rel.lower().endswith(".md"):
            errors.append(f"L{idx} ({rel}): solo se permiten archivos .md.")
            continue
        full = (repo_root / rel).resolve()
        if root_resolved not in full.parents:
            errors.append(f"L{idx} ({rel}): ruta fuera de {repo_root}.")
            continue
        if not full.is_file():
            errors.append(f"L{idx} ({rel}): el archivo no existe.")
            continue
        data = full.read_bytes()
        if len(data) > MAX_BYTES:
            errors.append(f"L{idx} ({rel}): supera el limite de 100 KB ({len(data)} bytes).")
            continue
        text = data.decode("utf-8", errors="replace")
        for label, rx in SECRET_PATTERNS:
            if rx.search(text):
                errors.append(f"L{idx} ({rel}): bloqueado por patron de secreto ({label}).")
                break
        else:
            entries.append((rel, data, hashlib.md5(data).hexdigest()))
    return entries, errors


def main():
    parser = argparse.ArgumentParser(description="Espejo por allowlist de C:\\context-os hacia Google Drive.")
    parser.add_argument("--dry-run", action="store_true", help="Valida y compara contra Drive sin escribir cambios.")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    allowlist_path = repo_root / "sync_allowlist.txt"
    secrets_dir = Path(os.environ.get("B1_SECRETS_DIR", Path.home() / ".b1-secrets"))
    sa_path = secrets_dir / "b1-drive-sync.json"
    env_path = secrets_dir / "drive.env"

    for p in (allowlist_path, sa_path, env_path):
        if not p.is_file():
            print(f"ERROR: No encuentro {p}", file=sys.stderr)
            sys.exit(1)

    env = load_env(env_path)
    drive_id = env.get("DRIVE_CONTEXT_OS_LIVE_ID", "")
    if not drive_id or "PEGA_AQUI" in drive_id:
        print("ERROR: DRIVE_CONTEXT_OS_LIVE_ID no configurado en drive.env.", file=sys.stderr)
        sys.exit(1)

    entries, errors = validate_allowlist(repo_root, allowlist_path)
    if errors:
        print("VALIDACION FALLIDA (no se subio nada):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    print(f"Validacion local OK: {len(entries)} archivos .md aprobados (<=100 KB, sin secretos).")
    token = get_access_token(sa_path)
    remote = list_drive_items(token, drive_id)
    print(f"Conexion Drive OK (CONTEXT_OS_LIVE): {len(remote)} elementos remotos detectados.")

    folder_ids = {"": drive_id}
    for rel, it in remote.items():
        if it.get("mimeType") == "application/vnd.google-apps.folder":
            folder_ids[rel] = it["id"]

    counts = {"create": 0, "update": 0, "skip": 0, "folders": 0}
    mode = "[DRY-RUN]" if args.dry_run else "[SYNC]"

    for rel, data, local_md5 in entries:
        parts = rel.split("/")
        cur_prefix = ""
        for folder in parts[:-1]:
            next_prefix = f"{cur_prefix}/{folder}" if cur_prefix else folder
            if next_prefix not in folder_ids:
                counts["folders"] += 1
                print(f"{mode} MKDIR  {next_prefix}/")
                if not args.dry_run:
                    folder_ids[next_prefix] = create_folder(token, folder, folder_ids[cur_prefix])
                else:
                    folder_ids[next_prefix] = "DRY_RUN_FOLDER"
            cur_prefix = next_prefix

        existing = remote.get(rel)
        if existing and existing.get("mimeType") != "application/vnd.google-apps.folder":
            if existing.get("md5Checksum") == local_md5:
                counts["skip"] += 1
                print(f"{mode} SKIP   {rel} (sin cambios)")
            else:
                counts["update"] += 1
                print(f"{mode} UPDATE {rel} ({len(data)} B)")
                if not args.dry_run:
                    update_file(token, existing["id"], data)
        else:
            counts["create"] += 1
            print(f"{mode} CREATE {rel} ({len(data)} B)")
            if not args.dry_run:
                upload_new_file(token, parts[-1], folder_ids[cur_prefix], data)

    allow_set = {rel for rel, _, _ in entries}
    orphans = [
        rel for rel, it in remote.items()
        if it.get("mimeType") != "application/vnd.google-apps.folder" and rel not in allow_set
    ]
    if orphans:
        print(f"AVISO: {len(orphans)} archivo(s) en Drive fuera de sync_allowlist.txt:")
        for o in sorted(orphans):
            print(f"  - {o}")

    print(
        f"Resumen {mode}: carpetas nuevas={counts['folders']}, "
        f"creados={counts['create']}, actualizados={counts['update']}, sin cambios={counts['skip']}."
    )


if __name__ == "__main__":
    main()
