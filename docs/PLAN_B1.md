---
documento: PLAN_B1
version: 1.0
actualizado: 2026-12-13
fuente_reglas: ../protocolo_global.md
guia_tecnica: ./ARQUITECTURA_Y_GUIA_B1.md
---

# Plan Maestro y Estado Vivo · Arquitectura B1

## Reglas de Sesión (Anti-Amnesia para el Asistente)
1. **Cero improvisación:** Prohibido proponer diseño o código sobre archivos no leídos literalmente en la conversación actual. Si falta un archivo, pedirlo por nombre exacto antes de opinar.
2. **Honestidad sobre límites:** No fingir memoria de otros chats ni acceso a contenido de archivos ZIP o locales no compartidos.
3. **Determinista primero y 0 € extra:** Aplicar el árbol de 5 filtros de `protocolo_global.md`. Cero frameworks de agentes, cero `except: pass` silenciosos y sin *scope creep*.
4. **Cierre obligatorio de sesión:** Al terminar cualquier sesión de trabajo, actualizar la sección `Estado Vivo y Próximo Paso` de este documento y hacer commit en Git.

---

## 1. Hoja de Ruta Completa (Por Compuertas)

### Fases Cerradas
* **Fase 1 · Congelar Protocolo Base — CERRADA:** `protocolo_global.md` v1.0, repositorio Git local `C:\context-os` y `archivo_frio/` en `.gitignore`.
* **Fase 2 · Auditoría de 5 Fuentes — CERRADA:** Inventario de Lab, Torre, Instinct, Grok Bot y agenda; selección de `#1 ops` y `#2 research`. *(Pendiente físico menor: archivar carpetas/tareas obsoletas en Lab y Torre).*
* **Fase 3A · Fontanería GitHub + Espejo Drive — CERRADA:** Repo privado `javiergonvega/context-os`, GCP `arquitectura-b1`, Drives `CONTEXT_OS_LIVE` e `INBOX_AGENTES`, `sync_drive.py` (18 `.md`, commit `2565f6d`) y `.b1-secrets`.
* **Fase 4 · Micro-Núcleo `hotl-core` — CERRADA:** Contenedor Docker `b1-hotl-core` (Python 3.11, SQLite WAL, `context_loader.py`, `llm_router.py`, `models.yaml`, `gateway.py`, commit `0fd9f87`).
* **Fase 5 · Telegram Inicial + Cartucho #1 (`ops`) — CERRADA (con deuda de saneamiento):** Pasarela Telegram, `cartridges/ops/monitor.py` sobre `omicron-motor` `:ro`, timeout 6s y AutoStart Docker (commit `84ee459`).
* **Fase 6 (ex-3B) · Red Privada Tailscale + Backups Verificables — CERRADA:** Túnel Tailscale Lab–Torre, backup cruzado SHA-256 (`hotl_state.db` y AmiBroker x86), tarea `B1-Backup-Diario` 03:30 y lectura `:ro` de `backup_status.json` en `monitor.py`.

---

### Fases Pendientes (Orden Estricto: Todo Validado en Lab antes de VPS)

#### Fase 7 · Saneamiento del Núcleo, Rediseño de Telegram y Mapa de Satélites — **SIGUIENTE**
**Objetivo:** Dejar un núcleo limpio, verificable y un bot de Telegram realmente útil a diario, además de fijar el reparto exacto entre los 3 satélites antes de construir el Cartucho #2.
* **7.1 Actualizar `protocolo_global.md` a v1.1** (revisión de 14 días prevista para 20/12/2026):
  * Incorporar **`Muse` (Meta)** junto a `Instinct` y `Grok Bot` en la Capa 4.
  * Eliminar la escalera de promoción por 15/5 rachas (`Nivel 2 -> Nivel 1`) y los 4 botones de veto genéricos en alertas técnicas; sustituir por aprobación humana explícita únicamente en acciones/propuestas críticas.
  * Alinear nombres de perfiles de modelos y regla de privacidad para operación a 0 € extra.
* **7.2 Saneamiento técnico de `hotl-core` + Tests de Regresión:**
  * Eliminar llamada LLM (`ops_triage`) y `except Exception: pass` en `cartridges/ops/monitor.py` (vigilancia 100 % determinista).
  * Corregir *mojibake* en `gateway.py`, integrar `b1_backups` en `/hoy` y `/sistema`, ampliar aviso de *Context Rot* (>14 días) a los 5 dominios y programar el **Corte P0 (19:45–08:00)** para avisos no críticos.
  * Montar suite mínima `unittest` (Python stdlib, sin librerías externas) que valide `ops`, `backups`, `state_db` y `router` antes de cada `docker compose up -d --build`.
* **7.3 Rediseño integral del bot de Telegram:**
  * Definir qué mensajes, comandos y botones aportan valor real diario desde el móvil (sin ruido ni votación inútil) y reconstruir `core/gateway.py` sobre ese contrato.
* **7.4 Reparto limpio de los 3 Satélites (`Instinct`, `Grok Bot`, `Muse`):**
  * Asignar tareas acotadas y sin solapamiento a cada uno (incluyendo decisión sobre `omicron-etoro`, `Editor video · Colaboraciones en medios`, poda de check-ins muertos en `Instinct` y solapamientos de contenido en `Grok Bot`).
* **Compuerta Fase 7:** `unittest` en verde, Telegram limpio y útil con Corte P0 activo, `b1_backups` + `omicron` visibles y mapa de 3 satélites cerrado sin duplicidades.

#### Fase 8 · Cartucho #2 (`research` Quant en Lab) — **PENDIENTE**
**Objetivo:** Sustituir estudios y backtests repetitivos con un flujo determinista y auditable en `HACEDORDINERO` apoyado en la bóveda AmiBroker `:ro` de `La Torre`.
* Definir contrato JSON exacto de entrada/salida y caso de uso #1 de `research` (tras leer `context-os/quant/`).
* Implementar patrón **descarga determinista + sandbox ciego** (Docker `--network none`, sin `.env`, `--memory 512m`, timeout 60 s).
* Validar salidas verificables en Telegram y almacenamiento de trazas/resultados en SQLite.
* **Compuerta Fase 8:** Cartucho #2 ejecuta al menos un estudio quant completo de extremo a extremo en el Lab con resultados reproducibles, 0 € extra y sin tocar `La Torre` en escritura.

#### Fase 9 · Despliegue 24/7 en VPS Hostinger — **PENDIENTE (solo tras cerrar Fases 7 y 8)**
**Objetivo:** Dejar de depender de tener `HACEDORDINERO` encendido 24/7.
* Aprovisionar VPS Hostinger (ya contratada): UFW cerrado salvo Tailscale, Docker, usuario no-root y secretos aislados.
* Migrar `hotl-core` + `ops` (y parte portable de `research` que no exija recursos pesados del Lab).
* Activar **heartbeat externo** (vigila caída de la propia VPS) y backup nocturno de `hotl_state.db` fuera de la VPS hacia `La Torre`.
* **Compuerta Fase 9:** `HACEDORDINERO` apagado durante 72 h y el sistema opera 24/7 sin fallos silenciosos ni alertas perdidas.

#### Higiene Diferida (sin prioridad bloqueante)
* Resolver bloqueo puntual de `OMICRON datos (paso-2-2)` cuando toque operar sus datos.
* Ejecutar archivado físico de carpetas/tareas viejas detectadas en Fase 2 en Lab y Torre (`Plan90dias`, `OneDrive abr-sep`, `excella 0.2.0`, tareas `Plan90_*`).
* Valorar añadir carpetas `.afl` externas de Codex a `EXTRA_AFL_DIRS` en `backup_b1.py`.

---

## 2. Estado Vivo y Próximo Paso (Punto de Guardado)
* **Fecha de corte:** 2026-12-13.
* **Último hito cerrado:** Fase 6 (Tailscale + backups cruzados verificados SHA-256 + `backup_status.json` en `:ro`) y consolidación documental (`ARQUITECTURA_Y_GUIA_B1.md` + `PLAN_B1.md`).
* **Bloque activo:** Arranque de **Fase 7** en una conversación limpia.
* **Próximo paso exacto:**
  1. Guardar `docs/ARQUITECTURA_Y_GUIA_B1.md` y `docs/PLAN_B1.md` en `C:\context-os` y hacer commit.
  2. Abrir conversación nueva adjuntando: `protocolo_global.md`, `ARQUITECTURA_Y_GUIA_B1.md`, `PLAN_B1.md` y los archivos de `C:\context-os\quant\` y `C:\context-os\negocio\` (más `contenido/`, `clases/`, `personal/` cuando toque el punto 7.4 de satélites).
  3. Ejecutar en orden **7.1 -> 7.2 -> 7.3 -> 7.4**.
