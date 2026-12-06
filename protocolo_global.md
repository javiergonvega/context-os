---
arquitectura: Modelo B1 (Micro-Núcleo Quirúrgico + Satélites Acotados)
version: 1.0
estado: CONGELADO
revisado: 2026-12-06
caducidad_revision_dias: 14
---

# Protocolo Global · Arquitectura HOTL (Modelo B1)

## 1. Principio Rector
Construir un sistema Human-Out-Of-The-Loop (HOTL) operado por una sola persona, agnóstico de proveedor de IA y libre de sobreingeniería. Se aplica el principio **Buy vs. Build**: lo repetitivo y comoditizado se delega en satélites reemplazables; el código propio se reserva únicamente para lógica estratégica, datos reales, verificación automática y control de estado.

## 2. Topología en 5 Capas
1. **Memoria Única (`C:\context-os` en Git privado):** Única fuente de verdad. Se refleja en modo solo lectura hacia `Google Drive/CONTEXT_OS_LIVE` exclusivamente por lista blanca. Jamás se edita en Drive.
2. **Micro-Núcleo Agnóstico (`hotl-core`):** Motor mínimo en Python estándar y Docker (sin frameworks de agentes tipo LangChain, CrewAI o AutoGen). Contiene cuatro piezas: `models.yaml` (enrutado por perfil de tarea), `state_db.py` (SQLite), `context_loader.py` (`:ro`) y `gateway.py` (CLI en pruebas -> Telegram en operación).
3. **Cartuchos Independientes:** Módulos aislados enchufados al núcleo. Un cartucho nunca accede a las tripas de otro; solo intercambia contratos JSON estrictos y salidas verificadas.
4. **Satélites Acotados (`Instinct` y `Grok Bot`):** Mano de obra táctica para rutinas repetitivas de bajo riesgo.
5. **Carril Interactivo (Fuera del motor):** Trabajo que exige criterio humano en vivo o es esporádico (docencia, entrevistas, decisión final de capital real). Cero código; solo plantillas y contexto en `context-os`.

## 3. Roles de Hardware y Portabilidad
* **PC Torre (Producción):** Bóveda pasiva intocable de AmiBroker e históricos. Prohibido instalar agentes o Docker experimental. Solo admite backup verificable y exportación `:ro` por Tailscale.
* **PC Lab (`HACEDORDINERO`):** Taller de desarrollo, depuración en Fase 4 y ejecución pesada aislada si procede. Ningún flujo crítico 24/7 puede depender a futuro de dejar el portátil encendido.
* **VPS Hostinger (Linux):** Destino 24/7 del contenedor `hotl-core` cuando supere validación local. Firewall UFW cerrado salvo Tailscale.
* **Reglas de portabilidad obligatorias (Lab -> VPS):** Cero librerías exclusivas de Windows, rutas 100 % por variables de entorno y Ollama fuera del camino crítico 24/7.

## 4. Fronteras de Satélites y Seguridad
* **Un solo dueño por carga:** Ninguna tarea se duplica entre un satélite y un cartucho propio.
* **Cables tontos unidireccionales:** Los satélites leen `CONTEXT_OS_LIVE` y sueltan archivos planos en `INBOX_AGENTES`. Nunca escriben en SQLite ni disparan procesos internos del Core.
* **Air-Gap estricto:** `C:\Jts`, `C:\ntws` y `archivo_frio` jamás se montan en Docker ni salen de local.
* **RGPD:** Datos identificables de alumnos y clientes no entran en `context-os` ni en carpetas compartidas con satélites; solo se trabajan anonimizados en el Carril Interactivo.

## 5. Política de Modelos y Presupuesto (Modo 0 € Extra en V1)
* **Agnosticismo:** Los cartuchos solicitan perfiles de capacidad (`fast_triage`, `writer_es`, `coder_quant`), nunca nombres de modelos comerciales. Cambiar de proveedor exige editar una sola línea en `models.yaml`.
* **Coste V1:** Python determinista (0 €) + tarifas planas actuales + créditos incluidos en cuenta de facturación para disparos quirúrgicos de API. Pago por uso directo solo se habilita tras estabilizar flujos.
* **Prohibición de capa gratuita sin facturación:** Ningún dato propietario, de negocio o lógica Quant se envía a endpoints gratuitos con cláusulas de entrenamiento.

## 6. Las 7 Salvaguardas Técnicas Obligatorias
1. **Triple freno de gasto:** Tope de reintentos y tokens por ejecución (`llm_router.py`), límite diario en SQLite (`state_db.py`) y alerta dura en el panel del proveedor por debajo de los créditos disponibles.
2. **Drive portable sin caducidad:** Prohibido depender de `G:\` dentro de Docker. Acceso por Cuenta de Servicio restringida únicamente a `CONTEXT_OS_LIVE` (`:ro`) e `INBOX_AGENTES` (escritura).
3. **Descarga determinista + Sandbox ciego:** Cuando un cartucho ejecuta código generado por IA, la descarga de datos la hace código fijo propio fuera del sandbox; el código dinámico corre en Docker con `--network none`, sin `.env`, `--memory 512m` y timeout de 60 s.
4. **Watchdog externo (*Dead-Man's Switch*):** `OMICRON datos` reporta fin de ejecución al Core; además, un *heartbeat* externo vigila si la propia VPS cae, junto con copia nocturna de SQLite fuera del servidor.
5. **Sincronización por lista blanca (*Allowlist*):** Solo suben a Drive las rutas declaradas en `sync_allowlist.txt`, tras pasar un validador de extensión (`.md`), tamaño (máx. 100 KB) y ausencia de patrones de secretos.
6. **Escalera de autonomía y feedback en 1 toque:** Ningún flujo nace autónomo (Nivel 2 por defecto). Promoción a Nivel 1 (ventana de veto) tras 15 ejecuciones limpias consecutivas en flujos diarios o 5 en semanales. Rechazos en Telegram con 4 botones fijos (`[Tono]`, `[Datos]`, `[Enfoque]`, `[Sobran cosas]`).
7. **Control de *Context Rot*:** Límite físico de 1.500 palabras en `reglas.md` y 1 página en `contexto.md` por dominio. Cualquier archivo sin revisar tras 14 días genera aviso automático.

## 7. Reglas Operativas P0 y Árbol de Asignación
* **Corte P0:** Silencio automático de notificaciones no críticas entre las 19:45 y las 08:00. Whitelist estricta en Telegram limitada al `CHAT_ID` propietario.
* **Árbol de 5 filtros para cada carga auditada:** (1) ¿Aporta valor hoy y no está duplicada? -> (2) ¿Es criterio humano en vivo? -> (3) ¿Basta Python determinista sin IA? -> (4) ¿Exige código, datos locales, SQLite o QA automático, o basta un satélite? -> (5) ¿Exige aislamiento pesado en Lab o corre ligera en VPS?