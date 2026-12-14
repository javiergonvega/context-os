---
documento: ARQUITECTURA_Y_GUIA_B1
version: 1.1
actualizado: 2026-12-14
fuente_reglas: ../protocolo_global.md
---

# Arquitectura y Guía Técnica · Modelo B1 (`hotl-core`)

## 1. Propósito y Principios
Sistema personal Human-Out-Of-The-Loop (HOTL) operado por una sola persona, agnóstico de proveedor de IA y a **coste 0 € extra/mes** (Python determinista + suscripciones de tarifa plana existentes + cuotas/créditos incluidos).

* **Determinista primero:** Si una tarea se resuelve con Python estándar, no lleva LLM.
* **Cero frameworks pesados:** Python 3.11 stdlib + Docker + SQLite WAL. Sin LangChain, CrewAI ni AutoGen.
* **Un solo dueño por carga:** Ninguna tarea se duplica entre `hotl-core` y los satélites.
* **Separación estricta:** El núcleo gestiona estado, contexto, presupuesto y mensajería; los cartuchos son módulos enchufables aislados que no tocan las tripas de otros cartuchos.

---

## 2. Topología de Hardware y Red

| Nodo | Rol | Estado | Reglas y Límites |
| :--- | :--- | :--- | :--- |
| **`HACEDORDINERO` (PC Lab)** | Taller de desarrollo y banco de pruebas integral (`hotl-core` + `ops` + `research`). | Activo (Python 3.11, Git 2.54, Docker 28.3, WSL, Tailscale). | Valida toda la arquitectura antes de migrar a producción 24/7. |
| **`La Torre` (Producción pasiva)** | Bóveda intocable de AmiBroker 32-bit (`C:\Program Files (x86)\AmiBroker`) e históricos OHLCV (`Torre-Supervisor.ps1`). | Activo (Python 3.13, Git 2.55, Tailscale `100.126.49.20`). | Prohibido instalar agentes o Docker experimental. Solo expone recursos SMB acotados (`b1-amibroker-ro` en `:ro` y `b1-backups\hotl-core`). |
| **VPS Hostinger (Linux)** | Destino futuro 24/7 de `hotl-core`. | Contratada, **en espera**. | No se migra nada hasta validar en Lab el micro-núcleo + `ops` + `research`. Llevará UFW cerrado salvo Tailscale, backup remoto SQLite y heartbeat externo. |

---

## 3. Las 5 Capas del Sistema

### Capa 1 · Memoria Única (`C:\context-os`)
* **Repositorio:** GitHub privado (`javiergonvega/context-os`, rama `master`). Única fuente de verdad; jamás se edita en Drive.
* **Dominios activos (18 `.md` en `sync_allowlist.txt`):** `protocolo_global.md` (v1.1) + `clases/`, `contenido/`, `negocio/`, `personal/`, `quant/`.
* **Espejo Google Drive (`scripts/sync_drive.py`):** Sincronización unidireccional por lista blanca hacia la Unidad compartida `CONTEXT_OS_LIVE` (validación `.md`, máx. 100 KB, filtro anti-secretos y MD5).
* **Air-Gap estricto:** `archivo_frio/`, `C:\Jts` y `C:\ntws` están excluidos de Git (`.gitignore`) y jamás se montan en Docker ni salen de local.
* **Documentación de gobierno (solo local, fuera de `sync_allowlist.txt`):** `docs/ARQUITECTURA_Y_GUIA_B1.md`, `docs/PLAN_B1.md` y `docs/SATELITES_B1.md`.

### Capa 2 · Micro-Núcleo (`C:\hotl-core`, contenedor `b1-hotl-core`)
Corre en Docker (`python:3.11-slim`, usuario no-root `b1core`, `restart: unless-stopped`), protegido por suite de regresión `unittest` (15 tests, Python stdlib):
* `core/state_db.py`: SQLite en modo WAL (`data/hotl_state.db`). Tablas activas: `runs`, `daily_budget` y `heartbeats` (retirada la mecánica de rachas 15/5; historial consultable con `get_recent_runs`).
* `core/context_loader.py`: Lectura `:ro` de `CONTEXT_OS_LIVE` vía API Drive con JWT RSA firmado en Python stdlib (Cuenta de Servicio `b1-hotl-agent`). Auditoría ligera (`include_content=False`) de *Context Rot* (`STALE_DAYS_LIMIT = 14` días) sobre los 5 dominios.
* `core/models.yaml` y `core/llm_router.py`: Enrutador por perfiles (`ops_triage`, `ops_summary`, `offline_fallback` / `rule-engine-v1`), tope diario de tokens en SQLite (`max_daily_tokens: 100000`, `max_daily_eur: 0.0`), `timeout_sec: 6` y `max_retries: 1`.
* `core/gateway.py`: Interfaz CLI (`status`, `dry-run`, `ops`, `telegram`) y bot de Telegram v2 restringido por whitelist al `TELEGRAM_CHAT_ID` propietario: `/hoy`, `/revisar` (1 mensaje consolidado), `/sistema`, `/historial`, `/ayuda`, `/test` oculto, parte matinal automático a las `08:05` (Madrid), avisos de recuperación (`alert -> ok`), aprobaciones reservadas a acciones críticas y **Corte P0 (`19:45–08:00 Europe/Madrid`)**.

### Capa 3 · Cartuchos (`C:\hotl-core\cartridges\`)
* **Cartucho #1 · `ops` (Operativo, 100 % determinista):** `cartridges/ops/monitor.py` + `cartridge.yaml`. *Dead-Man's Switch* en `:ro` (sin llamadas LLM ni `except: pass`) sobre:
  1. `OMICRON datos` (`/external/omicron-motor:ro` -> `estado/ultima_ejecucion_diaria.json` y `registros/latido.log`).
  2. Backups B1 (`/external/ops-status/backup_status.json:ro` -> objetivos `hotl_state` y `amibroker`).
  Umbral configurable `OPS_MAX_AGE_HOURS=36`.
* **Cartucho #2 · `research` (Siguiente · Fase 8):** Investigación y backtests quant apoyados en la bóveda OHLCV de AmiBroker (`:ro` vía Tailscale), bajo patrón **descarga determinista + sandbox ciego** (Docker `--network none`, sin `.env`, `--memory 512m`, timeout 60 s).

### Capa 4 · Satélites Acotados (en los extremos)
* **Satélites activos:** `Instinct` (WhatsApp), `Grok Bot` y `Muse` (Meta). Su inventario completo, reparto sin solapamientos y registro de poda se mantienen en **`docs/SATELITES_B1.md`** (v1.0).
* **Frontera:** Cada satélite cubre tareas concretas, repetitivas y de bajo riesgo sin solapamiento entre sí ni con `hotl-core`, respetando Corte P0 (`19:45–08:00`) y sin asumir procesos críticos 24/7.

### Capa 5 · Carril Interactivo
* Trabajo con criterio humano en vivo, docencia, podcast/radio, decisiones de capital real y cualquier dato con RGPD (alumnos/clientes anonimizados). Cero código propio.

---

## 4. Seguridad, Secretos y Backups Cruzados

### Cuentas de Servicio y Secretos (`%USERPROFILE%\.b1-secrets`, fuera de Git, montado `/secrets:ro`)
* **Proyecto GCP:** `arquitectura-b1` (Drive API habilitada).
* **Unidades compartidas Google Workspace:** `CONTEXT_OS_LIVE` e `INBOX_AGENTES`.
* **Credenciales aisladas:**
  * `b1-drive-sync.json`: Gestor de contenido solo en `CONTEXT_OS_LIVE` (usado por `sync_drive.py` en host).
  * `b1-hotl-agent.json`: Lector en `CONTEXT_OS_LIVE`, Colaborador en `INBOX_AGENTES` (usado por `hotl-core`).
  * `drive.env`: IDs `DRIVE_CONTEXT_OS_LIVE_ID` y `DRIVE_INBOX_AGENTES_ID`.
  * `core.env`: `GEMINI_API_KEY`, `GROQ_API_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`.

### Política de Privacidad a 0 €
* Ningún dato propietario Quant, código `.afl` estratégico ni información sensible de negocio o RGPD se envía a endpoints gratuitos con cláusulas de entrenamiento. A 0 € extra, esos procesos usan Python determinista, entorno local o herramientas ya cubiertas por suscripción sin entrenamiento.

### Backups Cruzados Verificables (`C:\hotl-core\scripts\backup_b1.py`)
* **Programación:** Tarea de Windows `B1-Backup-Diario` todos los días a las `03:30` en `HACEDORDINERO` (retención: 14 copias por objetivo).
* **Push (`hotl_state.db`):** `HACEDORDINERO` -> `\\100.126.49.20\b1-backups\hotl-core`. Snapshot WAL-safe (`docker exec` + `sqlite3.backup()`), `PRAGMA integrity_check == ok`, escritura atómica y verificación SHA-256 remota.
* **Pull (AmiBroker IP/Config):** `\\100.126.49.20\b1-amibroker-ro` -> `C:\b1-backups\amibroker`. Empaqueta `Formulas`, `Layouts`, `Formats`, `Notes`, `Scripts`, `CodeGen` + `.params/.prefs/.master/.layout/.afl/.format/.apx` de raíz (excluye `Data`, `Databases`, `AmiQuote` y `Reports`), valida `zipfile.testzip()` y SHA-256.
* **Manifiesto de estado:** `C:\hotl-core\ops-status\backup_status.json` (montado `:ro` en `b1-hotl-core`).

---

## 5. Operación y Comandos Rápidos

### Volúmenes y entorno de `C:\hotl-core\docker-compose.yml`
* **Variables clave:** `OMICRON_MOTOR_DIR`, `OPS_MAX_AGE_HOURS=36`, `BACKUP_STATUS_FILE`, `P0_QUIET_START=19:45`, `P0_QUIET_END=08:00`, `P0_TZ=Europe/Madrid`, `DAILY_BRIEF_TIME=08:05`.
* **Volúmenes:** `./data:/app/data`, `${USERPROFILE}/.b1-secrets:/secrets:ro`, `omicron-motor:/external/omicron-motor:ro`, `./ops-status:/external/ops-status:ro`.

### Comandos de Mantenimiento (PowerShell en `HACEDORDINERO`)
* **Compuerta de tests antes de desplegar:** `cd C:\hotl-core; python -m unittest discover -s tests -v`
* **Reconstruir y levantar núcleo:** `cd C:\hotl-core; docker compose up -d --build`
* **Estado del núcleo:** `docker exec b1-hotl-core python core/gateway.py status`
* **Chequeo manual `ops`:** `docker exec b1-hotl-core python core/gateway.py ops`
* **Ejecutar backup cruzado manual:** `python C:\hotl-core\scripts\backup_b1.py`
* **Sincronizar `context-os` a Drive:** `python C:\context-os\scripts\sync_drive.py`