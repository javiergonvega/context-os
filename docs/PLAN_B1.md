---
documento: PLAN_B1
version: 1.1
actualizado: 2026-12-14
fuente_reglas: ../protocolo_global.md
guia_tecnica: ./ARQUITECTURA_Y_GUIA_B1.md
mapa_satelites: ./SATELITES_B1.md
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
* **Fase 5 · Telegram Inicial + Cartucho #1 (`ops`) — CERRADA:** Pasarela Telegram, `cartridges/ops/monitor.py` sobre `omicron-motor` `:ro`, timeout 6s y AutoStart Docker (commit `84ee459`).
* **Fase 6 (ex-3B) · Red Privada Tailscale + Backups Verificables — CERRADA:** Túnel Tailscale Lab–Torre, backup cruzado SHA-256 (`hotl_state.db` y AmiBroker x86), tarea `B1-Backup-Diario` 03:30 y lectura `:ro` de `backup_status.json` en `monitor.py`.
* **Fase 7 · Saneamiento del Núcleo, Telegram v2 y Mapa de Satélites — CERRADA:**
  * **7.1:** `protocolo_global.md` v1.1 (commit `b3e9d47` + sync `CONTEXT_OS_LIVE`): `Muse`, perfiles reales de `models.yaml`, privacidad 0 € extra y eliminación de rachas 15/5.
  * **7.2:** Saneamiento de `hotl-core` (commit `c93c20f`): `ops` 100 % determinista sin LLM ni `except: pass`, sin *mojibake*, *Context Rot* en 5 dominios, Corte P0 (`19:45–08:00`) y suite `unittest`.
  * **7.3:** Bot Telegram v2 (commit `020dd7c`, 15 tests `unittest` en verde): `/hoy`, `/revisar` consolidado en 1 mensaje, `/sistema`, `/historial`, `/test` oculto, parte matinal automático `08:05` (Madrid), avisos de recuperación y aprobaciones solo en acciones críticas.
  * **7.4:** Mapa permanente `docs/SATELITES_B1.md` v1.0 + ajuste `personal/reglas.md`: reparto limpio entre `Instinct`, `Grok Bot` y `Muse` con Corte P0, registro personal/fuerza a demanda hacia Google Sheet, poda de 5 bots muertos + consolidación de X en `CEO`, y transición acotada de los 5 bots Quant públicos de `Grok Bot` hasta Fase 8.

---

### Fases Pendientes (Orden Estricto: Todo Validado en Lab antes de VPS)

#### Fase 8 · Cartucho #2 (`research` Quant en Lab) — **SIGUIENTE**
**Objetivo:** Sustituir estudios y backtests repetitivos (y absorber progresivamente el laboratorio Quant temporal de `Grok Bot`) con un flujo determinista y auditable en `HACEDORDINERO` apoyado en la bóveda AmiBroker `:ro` de `La Torre`.
* Leer `C:\context-os\quant\` (`contexto.md`, `reglas.md`, `inventario.md`, `descartadas.md`) y definir contrato JSON exacto de entrada/salida y caso de uso #1 de `research`.
* Implementar patrón **descarga determinista + sandbox ciego** (Docker `--network none`, sin `.env`, `--memory 512m`, timeout 60 s).
* Validar salidas verificables en Telegram y almacenamiento de trazas/resultados en SQLite + suite `unittest`.
* **Compuerta Fase 8:** Cartucho #2 ejecuta al menos un estudio quant completo de extremo a extremo en el Lab con resultados reproducibles, 0 € extra y sin tocar `La Torre` en escritura.

#### Fase 9 · Despliegue 24/7 en VPS Hostinger — **PENDIENTE (solo tras cerrar Fase 8)**
**Objetivo:** Dejar de depender de tener `HACEDORDINERO` encendido 24/7.
* Aprovisionar VPS Hostinger (ya contratada): UFW cerrado salvo Tailscale, Docker, usuario no-root y secretos aislados.
* Migrar `hotl-core` + `ops` (y parte portable de `research` que no exija recursos pesados del Lab).
* Activar **heartbeat externo** (vigila caída de la propia VPS) y backup nocturno de `hotl_state.db` fuera de la VPS hacia `La Torre`.
* **Compuerta Fase 9:** `HACEDORDINERO` apagado durante 72 h y el sistema opera 24/7 sin fallos silenciosos ni alertas perdidas.

#### Higiene Diferida (sin prioridad bloqueante)
* Resolver bloqueo puntual de `OMICRON datos (paso-2-2)` cuando toque operar sus datos.
* Revisar alerta de `b1_backups` ejecutando `python C:\hotl-core\scripts\backup_b1.py` (si el equipo estuvo apagado a las 03:30).
* Revisar los 17 `.md` de dominio antes del `2026-12-20` (evitar primer aviso de *Context Rot* >14 días).
* Ejecutar archivado físico de carpetas/tareas viejas detectadas en Fase 2 en Lab y Torre (`Plan90dias`, `OneDrive abr-sep`, `excella 0.2.0`, tareas `Plan90_*`).
* Valorar añadir carpetas `.afl` externas de Codex a `EXTRA_AFL_DIRS` en `backup_b1.py`.

---

## 2. Estado Vivo y Próximo Paso (Punto de Guardado)
* **Fecha de corte:** 2026-12-14.
* **Último hito cerrado:** **Fase 7 completa** (`7.1` `b3e9d47`, `7.2` `c93c20f`, `7.3` `020dd7c`, `7.4` `docs/SATELITES_B1.md` v1.0 + `personal/reglas.md`).
* **Acciones rápidas pendientes en apps externas (fuera de código):** ejecutar los mensajes de reconfiguración/poda en `Muse` (incluida exclusión de entrenamiento), `Instinct` y `Grok Bot`.
* **Bloque activo:** Arranque de **Fase 8 · Cartucho #2 (`research` Quant en Lab)** en una conversación limpia.
* **Próximo paso exacto:**
  1. Abrir conversación nueva adjuntando: `protocolo_global.md` (v1.1), `docs/ARQUITECTURA_Y_GUIA_B1.md` (v1.1), `docs/PLAN_B1.md` (v1.1), `docs/SATELITES_B1.md` (v1.0) y los 4 archivos de `C:\context-os\quant\` (`contexto.md`, `reglas.md`, `inventario.md`, `descartadas.md`).
  2. Definir el caso de uso #1 de `cartridges/research/` (contrato JSON, lectura `:ro` de AmiBroker por Tailscale y sandbox Docker `--network none`).