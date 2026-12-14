---
documento: SATELITES_B1
version: 0.1
estado: EN_AUDITORIA
actualizado: 2026-12-14
fuente_reglas: ../protocolo_global.md
---

# Mapa Vivo y Memoria de Satélites · Arquitectura B1 (Capa 4)

## 1. Reglas de Frontera (Inamovibles)
* **Un solo dueño por carga:** Ninguna tarea se duplica entre `hotl-core`, `Instinct`, `Grok Bot`, `Muse` y el Carril Interactivo.
* **Cables tontos:** Leen `CONTEXT_OS_LIVE` (`:ro`) si procede y sueltan entregables planos en `INBOX_AGENTES`. Nunca escriben en SQLite ni disparan procesos de `hotl-core`.
* **Cero criticidad 24/7:** Ningún watchdog, backup ni proceso crítico depende de un satélite.
* **Privacidad y RGPD:** Cero datos de alumnos/clientes, credenciales financieras ni código `.afl` / lógica Quant propietaria en satélites o endpoints gratuitos con entrenamiento.

---

## 2. Matriz Anti-Solapamiento (Dueño Único por Dominio)

| Dominio / Carga | Dueño único asignado | Satélites prohibidos | Estado |
| :--- | :--- | :--- | :--- |
| Vigilancia técnica (`ops`: OMICRON, backups, Context Rot) | `hotl-core` | Todos | Cerrado |
| Investigación Quant / backtests / AmiBroker | `hotl-core` (`research`) + Carril Interactivo | Todos | Planificado (Fase 8) |
| Personal (P0): rutinas, hábitos, recordatorios personales | `Instinct` *(por acotar)* | Pendiente | En auditoría |
| Contenido / Medios / Radar temático | *Reparto pendiente (`Grok Bot` vs `Muse`)* | `Instinct` | En auditoría |
| Negocio Digital (P1) / Seguimiento operativo no sensible | *Reparto pendiente (`Grok Bot` vs `Muse`)* | `Instinct` | En auditoría |
| Clases / Docencia / RGPD / Decisiones de capital | Carril Interactivo (humano) | Todos | Cerrado |

---

## 3. Inventario Auditado por Satélite

### 3.1 `Instinct` (WhatsApp)
* **Frontera declarada:** Uso estrictamente personal (P0). Prohibido clientes, alumnos, credenciales financieras y cuentas de Excella.
* **Capacidades técnicas confirmadas:** *PENDIENTE DE AUDITORÍA*
* **Memoria persistente actual:** *PENDIENTE DE AUDITORÍA*

| Tarea / Check-in | Frecuencia | Input / Contexto | Output / Acción | Uso real | Decisión (5 filtros) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *PENDIENTE DE AUDITORÍA* | - | - | - | - | - |

* **Asignación futura prevista:** *PENDIENTE (tras poda de check-ins muertos)*

---

### 3.2 `Grok Bot` (y sub-bots)
* **Frontera declarada:** *PENDIENTE DE AUDITORÍA*
* **Capacidades técnicas confirmadas:** *PENDIENTE DE AUDITORÍA*
* **Sub-bots / Personas detectados:** *PENDIENTE DE AUDITORÍA* *(revisar `omicron-etoro`, `Editor video · Colaboraciones en medios` y rutinas de contenido)*

| Sub-bot / Tarea | Frecuencia / Disparo | Fuentes / Inputs | Entregable / Canal | Solapamiento | Decisión (5 filtros) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *PENDIENTE DE AUDITORÍA* | - | - | - | - | - |

* **Asignación futura prevista:** *PENDIENTE*

---

### 3.3 `Muse` (Meta)
* **Frontera declarada:** *PENDIENTE DE AUDITORÍA*
* **Capacidades técnicas confirmadas:** *PENDIENTE DE AUDITORÍA (tareas programadas, web en vivo, lectura de archivos/Drive, memoria persistente, canal de entrega)*
* **Memoria persistente actual:** *PENDIENTE DE AUDITORÍA*

| Tarea / Flujo | Frecuencia / Disparo | Fuentes / Inputs | Entregable / Canal | Decisión (5 filtros) |
| :--- | :--- | :--- | :--- | :--- |
| *PENDIENTE DE AUDITORÍA* | - | - | - | - |

* **Asignación futura prevista:** *PENDIENTE*

---

## 4. Registro de Poda y Decisiones Cerradas (Anti-Regresión)
*(Toda tarea apagada, movida a `hotl-core` o descartada queda registrada aquí para no volver a duplicarla.)*

| Fecha | Satélite origen | Tarea / Sub-bot | Decisión | Motivo |
| :--- | :--- | :--- | :--- | :--- |
| *Sin registros aún* | - | - | - | - |