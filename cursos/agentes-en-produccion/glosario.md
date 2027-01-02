# Glosario: Agentes de IA en producción

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 90 términos.

## A

- **Agente** (agentes, agente de IA, agentes de IA). *Concepto.* Sistema en el que un modelo elige en cada vuelta el siguiente paso y las herramientas, a la vista de los resultados, hasta que da la tarea por terminada o salta un límite del código.
  - Usar cuando: No se pueden prever los pasos, el valor compensa el coste y los errores se detectan o se pueden deshacer.
  - No usar cuando: Los pasos son fijos; usa un flujo de trabajo, más barato y previsible.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>
- **Aislamiento de la ejecución** (entorno aislado, sandboxing). *Técnica.* Ejecutar código en un entorno donde, aunque haga lo peor posible, el daño quede dentro: sin red, sin privilegios, con ficheros de solo lectura y con límites de memoria, CPU, procesos y tiempo.
  - Usar cuando: El agente escribe código o ejecuta programas que nadie ha revisado.
  - No usar cuando: Basta con una operación conocida; ofrece una herramienta cerrada en lugar de ejecutar código.
  - Referencia: <https://docs.docker.com/engine/security/>
- **Análisis sin culpables** (blameless postmortem, postmortem sin culpables). *Técnica.* Documento que se escribe tras un incidente con su impacto, su cronología, sus causas y las acciones para que no se repita. Explica qué permitió el fallo en el sistema, sin señalar a personas.
  - Usar cuando: El incidente cumple un criterio fijado antes, como clientes afectados o dinero perdido.
  - No usar cuando: Es un fallo menor ya cubierto: basta con añadir el caso de evaluación y una nota en la tarea.
  - Referencia: <https://sre.google/sre-book/postmortem-culture/>
- **Ancla del registro** (ancla externa). *Concepto.* Copia de la última huella de un registro encadenado, guardada en un sistema donde quien escribe el registro no puede modificar nada. Permite detectar un final cortado o una cadena rehecha entera.
  - Referencia: <https://docs.python.org/3/library/hashlib.html>
- **Aprobación humana** (aprobaciones humanas, human in the loop). *Técnica.* Autorización que da una persona a una acción concreta antes de que se ejecute. Una aprobación válida muestra la acción real, está ligada a su huella, caduca, sirve una vez y la da alguien con autoridad distinto de quien la pide.
  - Usar cuando: La acción tiene impacto alto o no se puede deshacer, y el volumen permite leerla.
  - No usar cuando: Llegan miles al día o hay que decidir en milisegundos; usa límites deterministas, un plazo para anular y muestreo.
  - Referencia: <https://genai.owasp.org/agentic-applications-2026/asi09-human-agent-trust-exploitation/>
- **Auditoría del agente** (registro de auditoría, registro encadenado). *Técnica.* Registro de las decisiones y acciones del agente para saber quién hizo qué, en nombre de quién y con qué permiso. Si cada entrada incluye la huella de la anterior, se detectan los cambios, siempre que la última huella se guarde en otro sistema. No los impide.
  - Usar cuando: El agente mueve dinero, trata datos personales o actúa en nombre de otros.
  - No usar cuando: Solo se quiere saber por qué una ejecución tardó o falló; usa una traza.
  - Referencia: <https://genai.owasp.org/agentic-applications-2026/asi10-rogue-agents/>

## B

- **Bucle del agente**. *Concepto.* Programa que envía la conversación al modelo, ejecuta las herramientas que pide, añade los resultados y lo vuelve a llamar hasta que hay respuesta final o se cumple una condición de parada.
  - Referencia: <https://docs.ollama.com/capabilities/tool-calling>

## C

- **Caché de prefijo** (caché de prefijos, prompt caching). *Técnica.* Reutilización del trabajo ya hecho sobre el comienzo de una petición al modelo cuando ese comienzo es idéntico al de otra reciente. Reduce el coste y la espera de la entrada; no cambia la salida.
  - Usar cuando: Muchas peticiones empiezan igual: mismas herramientas, mismas instrucciones, historial que solo crece por el final.
  - No usar cuando: El comienzo cambia en cada petición o pasan horas entre ellas: mueve lo variable al final o reduce el contexto.
  - Referencia: <https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching>
- **Camino crítico**. *Concepto.* Secuencia de pasos, cada uno a la espera del anterior, que determina la duración total de una ejecución. Acortar un paso que no está en ella no reduce la espera.
  - Referencia: <https://www.anthropic.com/engineering/multi-agent-research-system>
- **Captura de contenido**. *Técnica.* Grabar en la telemetría las instrucciones, los mensajes y los argumentos y resultados de las herramientas. Las convenciones de OpenTelemetry piden que esté apagada por defecto y que la active el usuario de forma explícita.
  - Usar cuando: El entorno no tiene datos reales, o el almacén de telemetría cumple las normas de privacidad que te afectan.
  - No usar cuando: Hay datos personales y el almacén no está preparado: guarda el contenido fuera, con su propio control de acceso, y deja en el span solo la referencia.
  - Referencia: <https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md>
- **Clave de idempotencia** (claves de idempotencia). *Técnica.* Identificador de una intención que genera quien llama antes del primer intento y repite en los reintentos. El servidor lo guarda con el resultado y, si vuelve a llegar, no repite el efecto.
  - Usar cuando: La escritura puede repetirse de forma legítima, como emitir un vale, y hay que distinguir un reintento de una petición nueva.
  - No usar cuando: La operación ya es idempotente por naturaleza; basta una restricción de unicidad o fijar el valor.
  - Referencia: <https://github.com/ietf-wg-httpapi/idempotency/blob/main/draft-ietf-httpapi-idempotency-key-header.md>
- **Combinación peligrosa** (trifecta letal, regla de dos). *Concepto.* Situación en la que un mismo agente lee contenido no fiable, accede a datos privados y puede sacar información o cambiar el estado de un sistema. Con las tres piezas, un texto ajeno puede provocar un robo de datos; si falta una, ese ataque no se completa.
  - Referencia: <https://genai.owasp.org/llm2026/llm012026-prompt-injection/>
- **Compactación**. *Técnica.* Resumir una conversación que se acerca al límite de la ventana y continuar en una ventana nueva que empieza con ese resumen.
  - Usar cuando: Conversaciones largas y variadas cuyo hilo hay que conservar.
  - No usar cuando: Los datos que harán falta se conocen de antemano; guárdalos en notas o en el estado de la aplicación.
  - Referencia: <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- **Comparación pareada** (prueba pareada, comparaciones pareadas). *Técnica.* Comparación de dos versiones con los mismos casos que analiza la diferencia caso a caso, en lugar de comparar las dos medias por separado.
  - Usar cuando: Las dos versiones se pueden ejecutar sobre los mismos casos.
  - No usar cuando: Cada versión ha visto casos distintos, como en un reparto de tráfico; usa un análisis no pareado.
  - Referencia: <https://arxiv.org/abs/2411.00640>
- **Condición de parada** (condiciones de parada). *Concepto.* Regla del código que termina el bucle de un agente aunque el modelo quiera seguir: máximo de pasos, de tokens, de tiempo o de llamadas repetidas. Devuelve el motivo de la parada.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>
- **Conjunto de casos** (conjuntos de casos). *Concepto.* Colección de tareas con su entrada, su estado inicial y su criterio de éxito, con la que se evalúa siempre de la misma manera a las versiones de un agente.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Conjunto reservado** (casos reservados, conjunto de reserva). *Técnica.* Casos que no se miran ni se usan para ajustar el agente. Dan una estimación de cómo se comportará con peticiones que no ha visto quien lo mejora.
  - Usar cuando: Se ajustan instrucciones o herramientas mirando los fallos y hay que comprobar que la mejora vale para casos nuevos.
  - No usar cuando: Quieres depurar un fallo concreto; usa los casos de desarrollo.
  - Referencia: <https://arxiv.org/abs/2311.04850>
- **Contaminación de casos** (filtración de casos). *Concepto.* Entrada de los casos de evaluación, o de variantes suyas, en lo que el agente ve al construirse: instrucciones, ejemplos, memoria o datos de ajuste. Infla el resultado sin mejorar el agente.
  - Referencia: <https://arxiv.org/abs/2311.04850>
- **Contrato de una herramienta** (contrato de la herramienta). *Concepto.* Lo único que el modelo ve de una herramienta: su nombre, su descripción y el esquema de sus parámetros. Con eso decide si la usa y cómo.
  - Referencia: <https://modelcontextprotocol.io/specification/2026-07-28/server/tools>
- **Control de salida a la red** (control de salida, egress control). *Técnica.* Decidir a qué destinos puede conectarse un proceso, con una lista de permitidos y todo lo demás cerrado. Evita que un agente manipulado envíe datos fuera.
  - Usar cuando: El agente o el código que genera necesita llamar a alguna API.
  - No usar cuando: El código no necesita red; quítasela del todo.
  - Referencia: <https://www.anthropic.com/engineering/claude-code-sandboxing>
- **Control determinista** (controles deterministas). *Técnica.* Código que decide si una acción se permite y que, ante la misma acción y el mismo estado, da la misma respuesta. Se ejecuta entre la propuesta del modelo y el efecto, de modo que el modelo no puede convencerlo.
  - Usar cuando: La acción mueve dinero, saca datos o cambia un sistema.
  - No usar cuando: Hay que valorar el tono o el contenido de un texto; usa un clasificador y revisión por muestreo.
  - Referencia: <https://genai.owasp.org/llm2026/llm032026-excessive-agency/>
- **Convenciones semánticas** (convención semántica, semantic conventions). *Concepto.* Nombres y significados acordados para spans, métricas y atributos, para que distintas herramientas los entiendan igual. Las de IA generativa de OpenTelemetry viven en un repositorio propio y su estado es «Development»: pueden cambiar de forma incompatible.
  - Usar cuando: Se instrumenta un agente y se quiere poder cambiar de herramienta de observabilidad.
  - No usar cuando: El dato es propio del negocio, como el número de pedido: usa un espacio de nombres tuyo.
  - Referencia: <https://github.com/open-telemetry/semantic-conventions-genai>
- **Coste por tarea resuelta** (coste por tarea). *Métrica.* Gasto total dividido entre las tareas que el agente resuelve bien. Incluye las ejecuciones fallidas y, si se quiere el coste completo, lo que cuesta atender de otra forma lo que no resolvió.
  - Usar cuando: Se comparan modelos, versiones o configuraciones que no aciertan lo mismo.
  - No usar cuando: No hay forma de saber qué tareas se resolvieron: define antes el criterio de éxito y un evaluador, y mientras tanto usa el coste por ejecución.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Criterio de éxito** (criterios de éxito). *Concepto.* Condición medible que se fija antes de construir un agente para decidir si sirve. Dice qué se mide, sobre qué casos, con qué umbral y cómo se comprueba.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>

## D

- **Degradación controlada** (graceful degradation). *Técnica.* Seguir dando un servicio reducido cuando falta una pieza, en lugar de fallar del todo: un modelo de reserva, menos funciones o el traspaso a una persona.
  - Usar cuando: Una parte del servicio sigue siendo útil sin la pieza que falla.
  - No usar cuando: El servicio reducido puede causar un daño, como abonar sin comprobar: en ese caso, para y avisa.
  - Referencia: <https://sre.google/sre-book/addressing-cascading-failures/>
- **Delegación de acceso** (delegación con identidad propia, token exchange). *Concepto.* Una persona (sujeto) cede parte de sus derechos a un programa (actor) y quien recibe la petición ve a los dos. El RFC 8693 lo expresa en un token con los campos sub y act. En la suplantación, en cambio, el actor no se distingue.
  - Usar cuando: El agente actúa en nombre de un usuario identificado y hay que limitar y registrar sus acciones.
  - No usar cuando: Es una tarea sin usuario, como un informe nocturno; usa la identidad propia del agente con permisos solo para esa tarea.
  - Referencia: <https://www.rfc-editor.org/rfc/rfc8693>
- **Delegado confuso** (confused deputy). *Concepto.* Programa con más permisos que quien le habla y que los ejerce a petición suya sin comprobar si le corresponden. Un agente con una cuenta de servicio que ve todos los pedidos es un ejemplo.
  - Referencia: <https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/>
- **Despliegue canario** (canario, canary). *Técnica.* Poner la versión nueva a atender una parte pequeña del tráfico durante un tiempo y compararla con la estable en ese mismo periodo, para decidir si se amplía o se revierte.
  - Usar cuando: El cambio ya pasó las evaluaciones y hay tráfico suficiente para comparar.
  - No usar cuando: Hay tan poco tráfico que tardaría semanas en decir algo: apóyate en las evaluaciones y en la revisión a mano de las primeras conversaciones.
  - Referencia: <https://sre.google/workbook/canarying-releases/>
- **Despliegue en sombra** (prueba en sombra, traffic teeing). *Técnica.* La versión nueva recibe una copia del tráfico real y su respuesta se descarta; al cliente le responde la versión estable. Permite comparar las dos sin que el cliente note nada.
  - Usar cuando: Se quiere ver cómo se comporta una versión con peticiones reales antes de que atienda a nadie.
  - No usar cuando: Las herramientas que escriben no se pueden simular: usa un entorno de pruebas con datos propios o un canario pequeño.
  - Referencia: <https://sre.google/workbook/canarying-releases/>
- **Desviación del tráfico** (deriva de datos, drift). *Concepto.* Cambio en lo que recibe o en lo que hace un sistema respecto a un periodo de referencia, aunque nadie haya tocado la versión. Avisa de que algo es distinto; no dice si es peor.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>

## E

- **Ejecución duradera** (durable execution). *Técnica.* Forma de ejecutar un flujo en la que una plataforma guarda el historial de pasos y, tras una caída, lo reproduce para continuar donde estaba. Los pasos ya completados no se ejecutan otra vez: se usa su resultado guardado.
  - Referencia: <https://docs.temporal.io/workflow-execution>
- **Encadenado de llamadas** (encadenar llamadas). *Técnica.* Patrón de flujo en el que cada llamada al modelo trabaja con la salida de la anterior, con comprobaciones en código (puertas) entre los pasos.
  - Usar cuando: La tarea se divide en pasos fijos y el resultado de cada uno se puede comprobar.
  - No usar cuando: Los pasos dependen de cada caso; valora un agente.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>
- **Enrutado** (enrutar). *Técnica.* Patrón de flujo que clasifica la entrada y la envía a un tratamiento especializado, con sus propias instrucciones y herramientas.
  - Usar cuando: Hay tipos de entrada bien diferenciados y se pueden clasificar con fiabilidad.
  - No usar cuando: Casi todas las entradas mezclan varios tipos; usa un agente o atiende cada intención por separado.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>
- **Ensayo de fallos** (ensayos de fallos). *Técnica.* Prueba que provoca un fallo a propósito, en un entorno controlado, para comprobar cómo responde el sistema y si las trazas lo muestran.
  - Usar cuando: Antes de desplegar y después de cambiar reintentos, permisos o la parada de emergencia.
  - No usar cuando: No hay forma de limitar el daño; ensaya antes con servicios simulados.
  - Referencia: <https://sre.google/sre-book/addressing-cascading-failures/>
- **Estado final del entorno** (estado final). *Concepto.* Situación en la que queda el sistema cuando el agente termina: filas creadas, pedidos cambiados, mensajes enviados. Es la prueba de lo que ha hecho, frente a lo que dice que ha hecho.
  - Referencia: <https://arxiv.org/abs/2406.12045>
- **Evaluación de un agente** (evaluación del agente, evaluaciones del agente). *Técnica.* Prueba de un sistema de IA: se le da una entrada, se le deja trabajar y se aplica una lógica de calificación a lo que ha producido. Con agentes se repite varias veces y se informa de una tasa, no de un único aprobado.
  - Usar cuando: Cambia el modelo, las instrucciones, las herramientas o los datos, y hace falta saber si el agente ha mejorado o empeorado.
  - No usar cuando: La pieza es determinista, como una herramienta o un validador; ahí basta una prueba unitaria.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Evaluación en línea** (evaluación en producción, online evaluation). *Técnica.* Puntuar de forma continua una muestra de las ejecuciones reales, sin respuesta correcta escrita de antemano. Mide la calidad con el tráfico de verdad y complementa a los casos de prueba, que se ejecutan antes de desplegar.
  - Usar cuando: El agente ya atiende a clientes y hay que saber si su calidad se mantiene.
  - No usar cuando: Hay que decidir si una versión se despliega: para eso están los casos de evaluación y la puerta de calidad.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Evaluador determinista** (evaluadores deterministas). *Técnica.* Evaluador escrito en código que, con la misma entrada, da el mismo veredicto: compara el estado final, comprueba una regla sobre la trayectoria o valida un formato.
  - Usar cuando: El criterio se puede expresar como una condición comprobable.
  - No usar cuando: Hay que valorar el tono o la claridad de un texto libre; usa un modelo juez calibrado o una persona.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Evaluar y corregir**. *Técnica.* Patrón de flujo en el que se genera un borrador, se evalúa con un criterio concreto y, si no cumple, se repite con el motivo hasta un máximo de intentos.
  - Usar cuando: Hay un criterio claro y los comentarios mejoran el resultado de forma medible.
  - No usar cuando: El criterio es vago; genera una vez y traspasa los casos dudosos a una persona.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>

## F

- **Familia de casos** (familias de casos). *Concepto.* Grupo de casos que derivan del mismo problema: el original, sus reformulaciones y sus variantes de datos. Se reparte entera al mismo lado y cuenta como un solo dato independiente.
  - Referencia: <https://arxiv.org/abs/2411.00640>
- **Fatiga de aprobaciones** (approval fatigue). *Concepto.* Pérdida de atención de quien recibe demasiadas peticiones de aprobación y acaba aceptándolas sin leerlas. Se reduce con menos peticiones y se detecta con el tiempo de decisión y con solicitudes de control.
  - Referencia: <https://www.anthropic.com/engineering/claude-code-auto-mode>
- **Ficha del agente** (ficha de Nara). *Técnica.* Documento corto que recoge qué hace un agente, qué no hace, sus riesgos con sus controles y los criterios con los que se acepta.
  - Usar cuando: Antes de construir un agente que escribe en un sistema o atiende a personas, y cada vez que cambie su alcance.
  - No usar cuando: Es un prototipo personal sin datos reales; bastan unas líneas con el propósito y los límites.
  - Referencia: <https://www.nist.gov/itl/ai-risk-management-framework>
- **Flujo de trabajo** (flujos de trabajo). *Técnica.* Sistema en el que los pasos y su orden están escritos en el código. El modelo resuelve partes concretas, como clasificar o redactar.
  - Usar cuando: Los pasos se pueden escribir de antemano, aunque haya varias rutas.
  - No usar cuando: No se puede prever qué pasos hacen falta; valora un agente con límites.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>

## H

- **Herramienta** (herramientas). *Concepto.* Función que la aplicación ofrece a un modelo. El modelo pide usarla con unos argumentos; la aplicación los valida, la ejecuta y devuelve el resultado.
  - Referencia: <https://www.anthropic.com/engineering/writing-tools-for-agents>

## I

- **Idempotencia** (idempotente, idempotentes). *Concepto.* Propiedad de una operación cuyo efecto es el mismo si se ejecuta una vez que si se repite. Permite reintentar sin duplicar el efecto.
  - Referencia: <https://www.rfc-editor.org/rfc/rfc9110.html#name-idempotent-methods>
- **Incidente de producción** (gestión de incidentes). *Concepto.* Situación que daña o puede dañar a los usuarios y que exige una respuesta coordinada e inmediata, con una persona al mando, un registro de lo que se hace y comunicación a los afectados.
  - Referencia: <https://sre.google/sre-book/managing-incidents/>
- **Interruptor de circuito** (circuit breaker). *Técnica.* Componente que deja de llamar a un servicio que falla de forma repetida. Cerrado, deja pasar; abierto, rechaza al instante; semiabierto, deja pasar una prueba para saber si se ha recuperado.
  - Usar cuando: Un servicio puede estar caído durante minutos y cada llamada fallida cuesta espera o dinero.
  - No usar cuando: Los fallos son sueltos y breves: bastan los reintentos.
  - Referencia: <https://github.com/resilience4j/resilience4j>
- **Intervalo de confianza** (intervalos de confianza). *Métrica.* Rango calculado con un método que, si se repitiera la evaluación muchas veces con casos nuevos, contendría el valor verdadero en la proporción indicada, por ejemplo el 95 %.
  - Usar cuando: Informas de una tasa medida en una muestra de casos.
  - No usar cuando: Solo quieres saber si un caso concreto pasa; mira ese caso y su trayectoria.
  - Referencia: <https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm>
- **Intervalo de Wilson** (método de Wilson). *Métrica.* Intervalo de confianza para una proporción que se comporta bien con pocos casos y con tasas cercanas a 0 o a 1, y que no da límites por debajo de 0.
  - Usar cuando: Cada caso independiente da un acierto o un fallo.
  - No usar cuando: Hay varios intentos por caso; calcula el intervalo con la media de cada caso.
  - Referencia: <https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm>
- **Inyección de instrucciones** (inyección indirecta, prompt injection). *Concepto.* Una entrada altera el comportamiento del modelo de una forma que el desarrollador no previó. Es directa si la escribe quien conversa e indirecta si llega en un documento, una web o el resultado de una herramienta. Hoy no hay una prevención fiable: se limita lo que puede conseguir.
  - Referencia: <https://genai.owasp.org/llm2026/llm012026-prompt-injection/>

## K

- **Kappa de Cohen** (coeficiente kappa). *Métrica.* Medida del acuerdo entre dos evaluadores que descuenta el esperable por azar: (acuerdo observado - acuerdo esperado) / (1 - acuerdo esperado). Vale 1 si coinciden en todo y 0 si coinciden lo mismo que por azar.
  - Usar cuando: Comparas un juez con una persona, o dos personas entre sí, con categorías.
  - No usar cuando: Casi todos los casos son de una clase y kappa se vuelve inestable; mira además los errores de cada clase.
  - Referencia: <https://arxiv.org/abs/2406.12624>

## L

- **Línea de base** (versión de base). *Concepto.* Versión con la que se compara la candidata, normalmente la que está en producción, evaluada con los mismos casos y los mismos evaluadores.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Llamada única** (llamadas únicas). *Técnica.* Uso de un modelo en el que el código prepara el contexto, llama una sola vez y usa la respuesta. No hay pasos que decidir.
  - Usar cuando: Todo lo necesario cabe en el contexto y lo puede reunir el código antes de llamar.
  - No usar cuando: Hay que consultar datos que dependen de la respuesta; usa un flujo de trabajo o, si los pasos no se pueden prever, un agente.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>

## M

- **Manifiesto del agente** (manifiesto de versión). *Concepto.* Lista de todo lo que determina el comportamiento de una versión: modelo, instrucciones, herramientas y límites. Su huella identifica la versión.
  - Referencia: <https://sre.google/workbook/canarying-releases/>
- **Mediación completa** (complete mediation). *Concepto.* Principio por el que todas las peticiones a un recurso pasan por la comprobación de permisos, sin vías alternativas que la eviten.
  - Referencia: <https://genai.owasp.org/llm2026/llm032026-excessive-agency/>
- **Memoria del agente** (memoria entre sesiones). *Concepto.* Información que se guarda fuera de la ventana de contexto y se recupera en otra sesión. Cada recuerdo lleva dueño, origen, fecha y caducidad.
  - Usar cuando: El dato cambiará una respuesta futura y no está ya en otro sistema.
  - No usar cuando: El dato tiene un sistema de referencia, como el estado de un pedido; consúltalo allí.
  - Referencia: <https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents>
- **Métrica de evaluación** (métricas de evaluación). *Métrica.* Número que resume un aspecto del comportamiento del agente en un conjunto de casos: calidad, seguridad, coste o latencia. Solo sirve si está ligado a una decisión.
  - Usar cuando: Hay que comparar versiones o decidir si una se despliega.
  - No usar cuando: Nadie va a actuar según su valor; en ese caso, guárdala como dato de diagnóstico y no la pongas en el informe.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Mínimo privilegio** (privilegio mínimo, least privilege). *Concepto.* Dar solo el acceso que la tarea necesita, sobre los datos que necesita y durante el tiempo que lo necesita. En un agente, el permiso concedido es el daño posible si el modelo se equivoca o lo manipulan.
  - Referencia: <https://genai.owasp.org/llm2026/llm032026-excessive-agency/>
- **Modelo como juez** (modelo juez, LLM como juez, LLM-as-a-judge). *Técnica.* Uso de un modelo de lenguaje para calificar respuestas según una rúbrica o para elegir la mejor de dos. Tiene sesgos conocidos, como los de posición y longitud, y hay que calibrarlo con etiquetas humanas.
  - Usar cuando: El criterio pide interpretar texto libre y el volumen no permite que lo lea todo una persona.
  - No usar cuando: El criterio se comprueba con código; usa un evaluador determinista.
  - Referencia: <https://arxiv.org/abs/2306.05685>
- **Modelo de amenazas** (modelos de amenazas, threat model). *Técnica.* Descripción ordenada de qué se quiere proteger (activos), por dónde puede entrar un problema (entradas no fiables) y qué daño es posible (capacidades). Sirve para elegir los controles antes de construirlos.
  - Usar cuando: El agente lee texto de terceros, accede a datos privados o ejecuta acciones, y cada vez que se añade una herramienta, una fuente o un permiso.
  - No usar cuando: Es una llamada única al modelo sin herramientas ni datos privados; basta con validar la salida y limitar el consumo.
  - Referencia: <https://genai.owasp.org/llm2026/llm012026-prompt-injection/>
- **Muestreo de trazas** (muestreo, sampling). *Técnica.* Guardar solo una parte de las trazas. Si se decide al empezar (head), es barato, pero no se sabe aún cómo acabarán; si se decide al terminar (tail), se pueden guardar todas las que tienen errores o son lentas, a cambio de retenerlas en memoria.
  - Usar cuando: El volumen de trazas cuesta más de lo que aporta y la mayoría son ejecuciones normales.
  - No usar cuando: Hay muy poco tráfico o una norma obliga a conservar los registros: guárdalos todos y limita el contenido.
  - Referencia: <https://opentelemetry.io/docs/concepts/sampling/>

## O

- **Orquestador** (orquestadores). *Concepto.* Modelo que divide una tarea según la entrada, encarga cada parte a un trabajador y une los resultados. A diferencia de la paralelización, las partes no están fijadas en el código.
  - Usar cuando: La tarea es amplia, no cabe en un contexto y sus partes independientes no se conocen de antemano.
  - No usar cuando: El código puede enumerar las partes; paraleliza sin orquestador.
  - Referencia: <https://www.anthropic.com/engineering/multi-agent-research-system>

## P

- **Parada de emergencia** (kill switch). *Técnica.* Mecanismo que detiene una ejecución, una herramienta o todo el agente sin desplegar otra versión. Se comprueba antes de cada acción, no depende del modelo y no deshace lo ya ejecutado.
  - Referencia: <https://genai.owasp.org/agentic-applications-2026/asi10-rogue-agents/>
- **Paralelización de llamadas** (paralelizar). *Técnica.* Patrón de flujo que hace varias llamadas a la vez y combina sus resultados en el código, por secciones distintas o por votación sobre la misma tarea.
  - Usar cuando: Las partes son independientes y se conocen de antemano, o se necesitan varias opiniones independientes.
  - No usar cuando: Una parte necesita el resultado de otra; encadena los pasos.
  - Referencia: <https://www.anthropic.com/engineering/building-effective-agents>
- **pass@k**. *Métrica.* Probabilidad de que al menos uno de k intentos tenga éxito. Crece con k.
  - Usar cuando: Basta con un acierto y hay forma de reconocerlo, como varias propuestas de código que pasan por las pruebas.
  - No usar cuando: El cliente solo recibe un intento y espera que funcione cada vez; usa pass^k.
  - Referencia: <https://arxiv.org/abs/2406.12045>
- **pass^k**. *Métrica.* Probabilidad de que los k intentos tengan éxito. Baja con k y mide la constancia del agente.
  - Usar cuando: El agente atiende a clientes o actúa sin que nadie revise cada resultado.
  - No usar cuando: Se generan varias propuestas y se elige una que funciona; usa pass@k.
  - Referencia: <https://arxiv.org/abs/2406.12045>
- **Percentil** (percentiles, p50, p95, p99). *Métrica.* Valor por debajo del cual queda un porcentaje dado de los datos. El p95 de la latencia es el tiempo que no supera el 95 % de las peticiones; el p50 es la mediana.
  - Usar cuando: Los datos tienen una cola larga, como los tiempos de respuesta.
  - No usar cuando: Hay muy pocos datos: con 20 peticiones el p99 es solo la más lenta. Usa un percentil más bajo o junta más días.
  - Referencia: <https://sre.google/sre-book/service-level-objectives/>
- **Política de autorización** (políticas de autorización). *Técnica.* Función que recibe una acción concreta y su contexto, y decide si se permite y por qué regla. Se evalúa en código antes de cada acción y deniega lo que no conoce.
  - Usar cuando: El agente tiene herramientas que leen datos de personas o escriben en un sistema.
  - No usar cuando: Se puede retirar la capacidad: una herramienta que no existe no necesita política.
  - Referencia: <https://genai.owasp.org/llm2026/llm032026-excessive-agency/>
- **Presupuesto de contexto**. *Técnica.* Reparto de la ventana de contexto en partidas con un máximo cada una: instrucciones, herramientas, historial, datos, respuesta y margen.
  - Referencia: <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- **Prueba de McNemar** (McNemar exacta). *Técnica.* Prueba estadística para resultados binarios pareados. Solo usa los casos en que las dos versiones discrepan y mira si se reparten como lo haría una moneda.
  - Usar cuando: Comparas acierto o fallo de dos versiones en los mismos casos, con un resultado por caso.
  - No usar cuando: Hay varios intentos por caso o puntuaciones continuas; remuestrea las diferencias por caso.
  - Referencia: <https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/mcnemar.htm>
- **Puerta de calidad** (puertas de calidad). *Técnica.* Comprobación automática que decide si un cambio puede avanzar. Aplica unos umbrales a los resultados de la evaluación y bloquea con un código de salida distinto de 0.
  - Usar cuando: Un cambio de modelo, instrucciones o herramientas va a llegar a producción.
  - No usar cuando: Aún se está explorando y los casos cambian cada día; informa del resultado sin bloquear.
  - Referencia: <https://docs.github.com/en/actions/how-tos/create-and-publish-actions/set-exit-codes>
- **Punto de control** (puntos de control, checkpoint). *Técnica.* Estado de una ejecución guardado en un almacén que sobrevive a una caída, para reanudarla desde ahí sin repetir lo ya hecho.
  - Usar cuando: La ejecución es larga, cara o espera a una persona.
  - No usar cuando: Dura segundos y solo lee: es más sencillo empezar de nuevo.
  - Referencia: <https://docs.temporal.io/workflow-execution>

## R

- **Regresión del agente** (regresión de calidad, regresiones). *Concepto.* Algo que la versión anterior hacía bien y la nueva hace mal. Puede quedar oculta si la tasa global sube por otros casos.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Reintento con espera exponencial** (reintento, reintentos, backoff exponencial). *Técnica.* Repetir una llamada fallida dejando pasar cada vez más tiempo entre intentos, con una variación aleatoria (jitter) para que los clientes no coincidan. Lleva siempre un máximo de intentos y un plazo total.
  - Usar cuando: El error es transitorio y repetir la operación no duplica su efecto.
  - No usar cuando: El error es permanente, como un dato no válido: corrige la petición o devuelve el error al modelo para que la corrija.
  - Referencia: <https://sre.google/sre-book/addressing-cascading-failures/>
- **Reversibilidad de una acción** (acción reversible, acciones reversibles). *Concepto.* Medida en que una acción se puede deshacer por completo, con qué esfuerzo y en cuánto tiempo. Un dato que ha salido de la empresa no se recupera, aunque la operación fuera de lectura.
  - Referencia: <https://genai.owasp.org/llm2026/llm032026-excessive-agency/>
- **Reversión de un despliegue** (reversión, rollback). *Técnica.* Volver a la versión anterior conocida. Devuelve el comportamiento del agente a como estaba, pero no deshace lo que la versión retirada ya hizo, como las devoluciones creadas.
  - Usar cuando: La versión nueva cumple un criterio de reversión fijado antes de desplegar.
  - No usar cuando: El problema también está en la versión anterior o en una dependencia: reduce el servicio o para el agente.
  - Referencia: <https://sre.google/workbook/configuration-design/>
- **Rúbrica de evaluación** (rúbrica, rúbricas). *Técnica.* Criterios escritos con los que se califica una respuesta: qué se valora, qué significa cada veredicto y qué no debe contar. La usan igual las personas y el modelo juez.
  - Usar cuando: Dos personas pueden discrepar sobre si una respuesta es buena.
  - No usar cuando: El acierto es una igualdad exacta; usa una comparación en código.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>

## S

- **Salida estructurada** (salidas estructuradas). *Técnica.* Respuesta de un modelo con un formato acordado, normalmente JSON descrito con un esquema, para que la lea un programa. Hay que validar su sintaxis, su forma y su significado.
  - Usar cuando: El código necesita el dato para elegir una ruta, guardar una ficha o tomar una decisión.
  - No usar cuando: La respuesta la lee una persona; usa texto libre. Si lo que se quiere es ejecutar una acción, usa una herramienta.
  - Referencia: <https://docs.ollama.com/capabilities/structured-outputs>
- **Sesgo de longitud** (verbosity bias). *Concepto.* Tendencia de un modelo juez a preferir las respuestas largas aunque no sean más claras, mejores ni más exactas que otras cortas.
  - Referencia: <https://arxiv.org/abs/2306.05685>
- **Sistema multiagente** (sistemas multiagente). *Concepto.* Sistema en el que varios agentes, cada uno con su contexto y sus herramientas, colaboran en una tarea.
  - Usar cuando: Trabajo muy paralelizable, con información que no cabe en una ventana y un valor que paga el coste.
  - No usar cuando: Los agentes necesitan el mismo contexto o dependen mucho unos de otros; usa un solo agente.
  - Referencia: <https://www.anthropic.com/engineering/multi-agent-research-system>
- **Solicitud de control** (solicitudes de control). *Métrica.* Petición de aprobación preparada que debe rechazarse y que se mezcla con las reales para medir si se revisan de verdad. No se ejecuta aunque alguien la apruebe.
  - Referencia: <https://genai.owasp.org/agentic-applications-2026/asi09-human-agent-trust-exploitation/>
- **Span** (span, spans). *Concepto.* Unidad de trabajo dentro de una traza, con nombre, inicio, fin, atributos, estado y un padre. En un agente hay spans de la invocación del agente, de cada llamada al modelo y de cada herramienta.
  - Referencia: <https://opentelemetry.io/docs/concepts/signals/traces/>

## T

- **Tiempo hasta el primer token** (TTFT, time to first token). *Métrica.* Tiempo desde que se envía la petición hasta que llega el primer fragmento de la respuesta. Mide cuándo ve el usuario que algo ocurre, no cuándo termina.
  - Usar cuando: La respuesta se muestra a medida que se genera.
  - No usar cuando: El usuario necesita la respuesta entera para actuar: mide la duración total.
  - Referencia: <https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-latency>
- **Tiempo límite** (tiempos límite, timeout). *Técnica.* Tiempo máximo que se espera una respuesta antes de darla por perdida. Que se agote no dice si la operación llegó a hacerse: en una escritura, puede que sí.
  - Referencia: <https://sre.google/sre-book/addressing-cascading-failures/>
- **Traspaso a operación** (traspaso al equipo). *Técnica.* Entrega de un agente al equipo que lo va a operar: versión, reversión probada, alertas, parada de emergencia y limitaciones conocidas.
  - Usar cuando: Otra persona o equipo va a atender el agente, también en guardias.
  - No usar cuando: El agente aún no ha pasado su puerta de calidad; primero termina la evaluación.
  - Referencia: <https://sre.google/workbook/canarying-releases/>
- **Trayectoria del agente** (trayectoria de un agente, trayectorias). *Concepto.* Registro de un intento: respuestas del modelo, llamadas a herramientas con sus argumentos y resultados, en orden. Se usa para saber cómo ha llegado el agente al resultado.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- **Traza** (traza, trazas, trace). *Concepto.* Registro de una petición completa como un árbol de spans con un identificador común. En un agente muestra qué decidió el modelo en cada vuelta, qué herramientas usó, cuánto tardó y cuánto consumió.
  - Usar cuando: Hay que reconstruir qué hizo una ejecución concreta y por qué tardó, costó o falló.
  - No usar cuando: Solo interesa una tendencia, como la tasa de fallo por hora: usa una métrica, que es más barata y no depende del muestreo.
  - Referencia: <https://opentelemetry.io/docs/concepts/signals/traces/>

## U

- **Umbral de calidad** (umbrales de calidad). *Métrica.* Valor mínimo, o máximo si es un coste, que debe cumplir una métrica para que el cambio avance. Se fija antes de ver el resultado.
  - Usar cuando: La métrica es estable y alguien ha decidido qué nivel es aceptable.
  - No usar cuando: No conoces la variabilidad de la métrica; mide primero varias veces la versión actual.
  - Referencia: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>

## V

- **Ventana de contexto** (ventanas de contexto). *Concepto.* Cantidad máxima de tokens que un modelo puede tener en cuenta en una llamada. La comparten instrucciones, herramientas, historial, datos y la respuesta que se genera.
  - Referencia: <https://docs.ollama.com/context-length>
- **Versión del agente** (versiones del agente). *Concepto.* Conjunto cerrado de todo lo que determina el comportamiento de un agente: instrucciones, modelo, herramientas y configuración. Se identifica con una huella y se despliega y se revierte entero.
  - Usar cuando: Se cambia cualquiera de sus piezas, aunque sea una frase de las instrucciones.
  - No usar cuando: Cambian los datos que consulta, como el estado de un pedido: eso no es una versión. Si cambia una política, anota su fecha aparte.
  - Referencia: <https://docs.anthropic.com/en/docs/about-claude/models/model-ids-and-versions>
