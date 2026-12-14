---
arquitectura: Modelo B1 (Micro-Núcleo Quirúrgico + Satélites Acotados)
version: 1.1
estado: CONGELADO
revisado: 2026-12-14
caducidad_revision_dias: 14
---

# Protocolo Global · Arquitectura HOTL (Modelo B1)

## 1. Principio Rector
Construir un sistema Human-Out-Of-The-Loop (HOTL) operado por una sola persona, agnóstico de proveedor de IA y libre de sobreingeniería. Se aplica el principio **Buy vs. Build**: lo repetitivo y comoditizado se delega en satélites reemplazables; el código propio se reserva únicamente para lógica estratégica, datos reales, verificación automática y control de estado.

## 2. Topología en 5 Capas
1. **Memoria Única (`C:\context-os` en Git privado):** Única fuente de verdad. Se refleja en modo solo lectura hacia `Google Drive/CONTEXT_OS_LIVE` exclusivamente por lista blanca. Jamás se edita en Drive.
2. **Micro-Núcleo Agnóstico (`hotl-core`):** Motor mínimo en Python estándar y Docker (sin frameworks de agentes tipo LangChain, CrewAI o AutoGen). Contiene cuatro piezas: `models.yaml` + `llm_router.py` (enrutado por perfil de tarea con respaldo determinista), `state_db.py` (SQLite WAL), `context_loader.py` (`:ro`) y `gateway.py` (CLI y Telegram).
3. **Cartuchos Independientes:** Módulos aislados enchufados al núcleo. Un cartucho nunca accede a las tripas de otro; solo intercambia contratos JSON estrictos y salidas verificadas.
4. **Satélites Acotados (`Instinct`, `Grok Bot` y `Muse`):** Mano de obra táctica para rutinas concretas, repetitivas y de bajo riesgo. Nunca se confían procesos críticos 24/7 a satélites.
5. **Carril Interactivo (Fuera del motor):** Trabajo que exige criterio humano en vivo o es esporádico (docencia, entrevistas, decisión final de capital real). Cero código; solo plantillas y contexto en `context-os`.

## 3. Roles de Hardware y Portabilidad
* **PC Torre (Producción):** Bóveda pasiva intocable de AmiBroker e históricos. Prohibido instalar agentes o Docker experimental. Solo admite backup verificable y exportación `:ro` por Tailscale.
* **PC Lab (`HACEDORDINERO`):** Taller de desarrollo y validación integral previa a VPS (y ejecución pesada aislada si procede). Ningún flujo crítico 24/7 puede depender a futuro de dejar el equipo encendido.
* **VPS Hostinger (Linux):** Destino 24/7 del contenedor `hotl-core` cuando supere validación local. Firewall UFW cerrado salvo Tailscale.
* **Reglas de portabilidad obligatorias (Lab -> VPS):** Cero librerías exclusivas de Windows, rutas 100 % por variables de entorno y Ollama fuera del camino crítico 24/7.

## 4. Fronteras de Satélites y Seguridad
* **Un solo dueño por carga:** Ninguna tarea se duplica entre `hotl-core` y los satélites, ni entre los propios satélites (`Instinct`, `Grok Bot` y `Muse`).
* **Cables tontos unidireccionales:** Los satélites leen `CONTEXT_OS_LIVE` (`:ro`) y sueltan archivos planos en `INBOX_AGENTES`. Nunca escriben en SQLite ni disparan procesos internos del Core, ni asumen procesos críticos 24/7.
* **Air-Gap estricto:** `C:\Jts`, `C:\ntws` y `archivo_frio` jamás se montan en Docker ni salen de local.
* **RGPD:** Datos identificables de alumnos y clientes no entran en `context-os` ni en carpetas compartidas con satélites; solo se trabajan anonimizados en el Carril Interactivo.

## 5. Política de Modelos, Presupuesto y Privacidad (Modo 0 € Extra en V1)
* **Determinista primero y agnosticismo:** Si una tarea se resuelve con Python estándar, no lleva LLM. Cuando un flujo requiera IA, solicita perfiles declarados en `core/models.yaml` (actualmente `ops_triage`, `ops_summary` y el respaldo determinista `offline_fallback`; los perfiles futuros se añaden solo al activarse un caso de uso que los justifique), nunca nombres de modelos comerciales. Cambiar de proveedor exige editar una sola línea en `models.yaml`.
* **Coste V1 (0 € extra/mes):** Python determinista (0 €) + suscripciones de tarifa plana existentes + cuotas/créditos incluidos (`max_daily_eur: 0.0` y tope diario de tokens en `models.yaml` / SQLite). El pago por uso directo solo se habilita tras estabilizar flujos y por decisión explícita.
* **Política de privacidad a 0 € extra:** Ningún dato propietario Quant, código `.afl` estratégico ni información sensible de negocio o con RGPD se envía a endpoints gratuitos con cláusulas de entrenamiento (incluidas cuotas gratuitas de API). A 0 € extra, esos procesos usan únicamente Python determinista, entorno local o herramientas ya cubiertas por suscripción sin entrenamiento; las cuotas gratuitas de API quedan acotadas a metadatos operativos no sensibles.

## 6. Las 7 Salvaguardas Técnicas Obligatorias
1. **Triple freno de gasto:** Tope de reintentos (`max_retries`), timeout (`timeout_sec`) y tokens por ejecución (`models.yaml` / `llm_router.py`), límite diario en SQLite (`state_db.py`) y alerta dura en el panel del proveedor por debajo de los créditos disponibles.
2. **Drive portable sin caducidad:** Prohibido depender de `G:\` dentro de Docker. Acceso por Cuenta de Servicio restringida únicamente a `CONTEXT_OS_LIVE` (`:ro`) e `INBOX_AGENTES` (escritura).
3. **Descarga determinista + Sandbox ciego:** Cuando un cartucho ejecuta código generado por IA, la descarga de datos la hace código fijo propio fuera del sandbox; el código dinámico corre en Docker con `--network none`, sin `.env`, `--memory 512m` y timeout de 60 s.
4. **Watchdog externo (*Dead-Man's Switch*):** Vigilancia determinista en `:ro` sobre los testigos de ejecución de `OMICRON datos` y el manifiesto de backups cruzados verificados B1 (`hotl_state.db` y AmiBroker); al migrar a VPS se añaden *heartbeat* externo (que vigila la caída de la propia VPS) y copia nocturna de SQLite fuera del servidor.
5. **Sincronización por lista blanca (*Allowlist*):** Solo suben a Drive las rutas declaradas en `sync_allowlist.txt`, tras pasar un validador de extensión (`.md`), tamaño (máx. 100 KB) y ausencia de patrones de secretos.
6. **Control humano en acciones críticas:** Se eliminan la escalera automática por rachas (15/5) y los botones genéricos de veto en alertas técnicas. Las alertas informativas y chequeos deterministas notifican sin votación; la aprobación humana explícita en Telegram se reserva únicamente para acciones o propuestas críticas.
7. **Control de *Context Rot*:** Límite físico de 1.500 palabras en `reglas.md` y 1 página en `contexto.md` por dominio. Cualquier archivo sin revisar tras 14 días genera aviso automático.

## 7. Reglas Operativas P0 y Árbol de Asignación
* **Corte P0:** Silencio automático de notificaciones no críticas entre las 19:45 y las 08:00. Whitelist estricta en Telegram limitada al `CHAT_ID` propietario.
* **Árbol de 5 filtros para cada carga auditada:** (1) ¿Aporta valor hoy y no está duplicada? -> (2) ¿Es criterio humano en vivo? -> (3) ¿Basta Python determinista sin IA? -> (4) ¿Exige código, datos locales, SQLite o QA automático, o basta un satélite? -> (5) ¿Exige aislamiento pesado en Lab o corre ligera en VPS?