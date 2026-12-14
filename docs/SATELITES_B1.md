---
documento: SATELITES_B1
version: 1.0
estado: CERRADO
actualizado: 2026-12-14
fuente_reglas: ../protocolo_global.md
---

# Mapa Vivo y Memoria de Satélites · Arquitectura B1 (Capa 4)

## 1. Reglas de Frontera (Inamovibles)
* **Un solo dueño por carga:** Ninguna tarea se duplica entre `hotl-core`, `Instinct`, `Grok Bot`, `Muse` y el Carril Interactivo.
* **Cables tontos y satélites reemplazables:** Los datos personales o registros viven en archivos propios (Google Sheets / Excel / `/workspace`) y no atrapados en el chat. Nunca escriben en SQLite ni disparan procesos de `hotl-core`.
* **Cero criticidad 24/7:** Ningún watchdog, backup ni proceso crítico depende de un satélite (Grok Bot agota cuota periódicamente; Muse/Instinct no son tiempo real).
* **Corte P0 (`19:45–08:00` hora Madrid):** Ningún satélite envía rutinas ni avisos programados en esa franja.
* **Privacidad y RGPD:** Cero datos identificables de alumnos/clientes, cero credenciales financieras y cero código `.afl` o lógica Quant propietaria en satélites.

---

## 2. Matriz Anti-Solapamiento (Dueño Único por Dominio)

| Dominio / Carga | Dueño único asignado | Satélites prohibidos | Estado |
| :--- | :--- | :--- | :--- |
| Vigilancia técnica (`ops`: OMICRON, backups B1, Context Rot, Telegram v2) | `hotl-core` | Todos | Cerrado (Fase 7) |
| Investigación Quant propietaria / AmiBroker / `.afl` | `hotl-core` (`research`) + Carril Interactivo | Todos | Planificado (Fase 8) |
| Laboratorio Quant público (paper-trading datos públicos FRED/OCDE/Yahoo) | `Grok Bot` *(transición acotada hasta Fase 8)* | `Instinct`, `Muse` | En transición |
| Personal (P0): peso, fuerza, ejercicio, dieta (a demanda -> Sheet propio) | `Instinct` | `Grok Bot`, `Muse` | Cerrado |
| Operativa Google: Gmail personal, `Agenda BASE`, `Centros y AMPAs` | `Instinct` | `Grok Bot`, `Muse` | Cerrado |
| Marca y contenido en **X** (`@JavierGonVega`) + Antena pública de sistemas en X | `Grok Bot` (`CEO` + `X Trading Systems Scanner`) | `Instinct`, `Muse` | Cerrado |
| Podcast/YouTube *Aromas de Rentabilidad* + Registro de medios (`.xlsx`) | `Grok Bot` (`Editor video`) | `Instinct`, `Muse` | Cerrado |
| RRSS de **Meta** (Instagram, Facebook, Threads) + Combustible editorial Meta + vídeo/audio Meta | `Muse` | `Instinct`, `Grok Bot` | Cerrado |
| Clases / Docencia / RGPD / Radio en vivo / Decisiones de capital | Carril Interactivo (humano) | Todos | Cerrado |

---

## 3. Inventario Cerrado por Satélite

### 3.1 `Instinct` (WhatsApp)
* **Frontera declarada:** Personal (P0) + Operativa Google (Gmail personal `javierg.vega@gmail.com`, Calendar personal/Excella, Drive personal). Prohibido RGPD (alumnos/clientes), credenciales financieras y Quant (`OMICRON`, `eToro`, `FRED`).
* **Integraciones verificadas:** Gmail personal, Google Calendar (personal + Excella), Google Drive personal, WhatsApp (ventana de 24 h). Sin acceso a `javier@excellacapital.com` ni a PC local.

| Tarea / Flujo activo | Frecuencia / Hora (Madrid) | Entregable / Destino | Estado |
| :--- | :--- | :--- | :--- |
| Registro personal, fuerza, ejercicio y dieta | **100 % a demanda** | Filas en Google Sheet `B1_Registro_Personal` (`Peso`, `Fuerza`, `Habitos_Dieta`) | Activo (nuevo) |
| Resumen semanal personal | Domingo `18:30` *(solo si hubo datos)* | WhatsApp | Activo (condicional) |
| `Centros y AMPAs` (30 fichas/tanda) | Diario `11:00` y `18:00` | Índice en Drive + **1 solo mensaje** por tanda en WhatsApp | Activo |
| Control `Gmail` personal | Barrido horario; control diario `19:30` (Corte P0) | Aviso solo si hay algo relevante | Activo |
| `Agenda BASE` | Diario `09:00` | Bloques en Calendar Excella | Activo |
| Recordatorios puntuales | `18/12` (CIEE, ingresos/BASE, thePower), `13/01` (pack Excella) | WhatsApp | Activo |

### 3.2 `Grok Bot` (8 bots activos: 3 permanentes + 5 en transición hasta Fase 8)
* **Frontera declarada:** Ecosistema **X**, edición de *Aromas de Rentabilidad* + registro de medios, antena pública de sistemas en X y laboratorio temporal de paper-trading con datos 100 % públicos hasta migración a Fase 8.
* **Integraciones verificadas:** X (lectura pública/seguidores; nunca publica ni actúa), `/workspace` compartido, web en vivo y conector Google Drive personal. **Nota técnica:** `INBOX_AGENTES` (Unidad compartida de Workspace) no es visible desde el conector actual de Grok Bot.
* **Riesgo asumido en transición:** Todos los bots comparten la cuota de Grok Bot (agotada el 11-dic); si el bloque Quant vuelve a tumbar `CEO` o `Editor video`, se adelanta su apagado a la Fase 8.

| Bot | Rol único | Rutinas activas (hora Madrid, Corte P0) | Entregable | Permanencia |
| :--- | :--- | :--- | :--- | :--- |
| **`CEO`** *(absorbe `Pico` + `Content Generation`)* | Dueño único de X (`@JavierGonVega`): seguidores, ideas, borradores con rúbrica, menciones Sherlock, volante semanal y replies | Seguidores `17:00`; Ideas X `09:00` (plan actualizado); Menciones Sherlock `L-X-V 09:00`; Volante semanal `L 09:30`; Replies virales `08:00` y **`19:30`** | Chat + `/workspace/ceo-x-followers/`, `/workspace/marca/`, `/workspace/sherlock-libro/` | Permanente |
| **`Editor video`** | Edición podcast/YouTube *Aromas de Rentabilidad* + registro de apariciones en medios | `Colaboraciones en medios` diario `09:00` | `/workspace/medios/colaboraciones_medios.xlsx` + `/workspace/aromas/out` | Permanente |
| **`X Trading Systems Scanner`** | Antena pública pasiva de sistemas con reglas explícitas en X | `L-V 08:00` | Chat + `/workspace/trading-systems-scanner/log.md` | Permanente |
| **`Data Equity Agent`** | Limpieza de datos 100 % públicos (FRED/OCDE/Yahoo/French) | Diario lab. `08:30`; French día 10 `09:00`; Carry `04/01/2027` (`08:00` y **`19:30`**) | `/workspace/data-equity/salida/` | Transición -> Fase 8 |
| **`Backtest & Signal Agent`** | Backtests públicos y paper-trading carry A/B/C | Learning loop `L 09:00`; Paper carry mensual días 2–16 `10:00` (desde `04/01/2027`) | `/workspace/backtests/` | Transición -> Fase 8 |
| **`Portfolio Optimizer Agent`** | Pesos A/B/C en papel (11 ETF, vol ~10 %) | `L 08:30` | `/workspace/portfolio-optimizer/` | Transición -> Fase 8 |
| **`Risk & Monitoring Agent`** | Métricas de riesgo en papel (cierres diarios) | Diario lab. `08:30` (avisa solo si hay alerta) | `/workspace/risk/informes/` | Transición -> Fase 8 |
| **`Research Constraint Agent`** | Cuello de botella semanal de research público | `L 11:00` | `/workspace/research-constraint/` | Transición -> Fase 8 |

### 3.3 `Muse` (Meta)
* **Frontera declarada:** Contenido público y gestión de **Instagram, Facebook y Threads** + edición de vídeo/audio para Meta. Prohibido Personal/salud, RGPD, finanzas internas de Excella y Quant (memoria general compartida entre chats).
* **Integraciones y privacidad:** Cuentas conectadas IG/FB/Threads, web en tiempo real, lectura/edición de audio y vídeo, exportación `.md/.txt/.csv`. Sin conexión a Google Drive. **Obligatorio:** activar exclusión de entrenamiento en **Ajustes > Controles de datos**.

| Tarea / Flujo activo | Frecuencia / Hora (Madrid) | Enfoque | Estado |
| :--- | :--- | :--- | :--- |
| `Resumen de mercados` | `L-V ~08:29` | Combustible editorial (ángulos/guiones para IG/FB/Threads) | Activo (reencuadrado) |
| `Vigía` | `L ~09:10` | Combustible editorial para Meta | Activo (reencuadrado) |
| `Radar` | `X y V ~17:32` | Combustible editorial para Meta | Activo (reencuadrado) |
| `Threads diario` | Diario `~17:54` | Publicación/borrador Threads | Activo |
| `Comentarios` | `L-X-V` **`19:15` (movido de `20:53`)** | Revisión de comunidad dentro de Corte P0 | Activo (ajustado) |
| Pieza `Bitcoin/cuántico` | Única `16/12 12:00` | Producción puntual | Activo |

---

## 4. Registro de Poda y Decisiones Cerradas (Anti-Regresión)

| Fecha | Satélite origen | Tarea / Sub-bot | Decisión | Motivo |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-14 | `Instinct` | Check-in mañana (10:00), check-in noche (22:30) y resumen domingo (23:30) | **Apagado** | 0/14 respuestas reales y violación de Corte P0; sustituido por registro a demanda -> Google Sheet. |
| 2026-12-14 | `Instinct` | `LinkedIn` semanal y `Digest de inversión` (12:00) | **Apagado** | Sin uso verificado en 14 días (`D2.2B`). |
| 2026-12-14 | `Instinct` | Seguimiento `OMICRON`, `Codex`, `FRED` y `eToro` (incl. revisión 21/12) | **Eliminado** | Invade frontera de `hotl-core` y Carril Interactivo. |
| 2026-12-14 | `Grok Bot` | `Curriculum Design`, `Assessment & Feedback`, `Example & Simulation`, `Personalization` | **Podado (4 bots)** | 0 rutinas activas, sin encargos desde 22/11; la docencia es Carril Interactivo. |
| 2026-12-14 | `Grok Bot` | `Arquitecto de Agentes` | **Podado (1 bot)** | Auditaba la arquitectura obsoleta BASE; sustituido por `docs/` en `C:\context-os`. |
| 2026-12-14 | `Grok Bot` | `Pico` y `Content Generation Agent` | **Consolidados en `CEO` y apagados** | 3 bots solapando X (`G1A`); rutinas útiles absorbidas en `CEO` y envío de las 20:00 movido a `19:30`. |
| 2026-12-14 | `Grok Bot` | `cierre-ibex` (`CEO`) y `Paper trading capa diaria de riesgo` (`Backtest`) | **Eliminadas** | Rutinas pausadas y obsoletas. |
| 2026-12-14 | `Grok Bot` | `omicron-etoro` | **Descartado (inexistente)** | Confirmado en auditoría que no existe bot, rutina ni plugin eToro. |