# Auditoría y parada de emergencia

## Objetivos de aprendizaje

- **4.4.3** Registrar una auditoría que permita reconstruir y detener una ejecución.

## Auditoría no es lo mismo que traza

Una **auditoría** (*audit log*) es un registro de las decisiones y acciones del agente, pensado para responder después a «¿quién hizo qué, en nombre de quién, con qué permiso y qué pasó?». Se parece a una traza, pero tiene otra finalidad:

| | Traza (módulo 31) | Auditoría |
|---|---|---|
| Pregunta | ¿Por qué tardó o falló? | ¿Quién hizo qué y con qué autorización? |
| Cobertura | Se puede muestrear | **Todas** las acciones con efecto y los rechazos |
| Conservación | Días o semanas | Lo que exija el negocio o la ley |
| Quién escribe | Cualquier componente | El punto de control |
| Si no se puede escribir | Se sigue | **No se ejecuta** la acción |

La última fila es una decisión seria: si el registro falla, las escrituras se detienen. Una acción que no se pudo anotar no se podrá explicar.

## Qué guardar

Para cada acción: ejecución, instante, sujeto y actor, herramienta y argumentos, versión del agente, decisión y regla, aprobación (huella y persona) y resultado. Con eso se reconstruye una ejecución sin repetirla, cosa que con un modelo no determinista no funcionaría.

**Se anota antes y después.** Si solo se escribe al terminar, una caída a mitad deja una acción hecha y sin rastro. La entrada previa («voy a ejecutar») más la posterior («resultado») permiten ver las que quedaron a medias.

**Se guarda lo justo.** El registro contiene datos personales y se conserva mucho tiempo. Referencias en vez de contenidos, secretos censurados y acceso restringido. Los campos y la correlación se explican en [Logs estructurados](/c/informatica-basica/modulo/32-observabilidad/02-logs-estructurados).

## Detectar cambios: encadenar huellas

Quien hace algo indebido tiene interés en retocar el registro. En un **registro encadenado**, cada entrada incluye la huella de la anterior:

```mermaid
flowchart LR
    E1["🧾 <b>Entrada 1</b><br/>huella b1ad78"] --> E2["🧾 <b>Entrada 2</b><br/>anterior b1ad78"]
    E2 --> E3["🧾 <b>Entrada 3</b><br/>anterior 63440b"]
    E3 --> U["🔗 <b>Última huella</b>"]
    U -->|"se copia al cerrar"| F["🏦 <b>Ancla</b><br/>en otro sistema"]
    V{"🔍 <b>Verificar</b>"}
    E3 --> V
    F --> V
    class E1,E2,E3,U dato
    class F servicio
    class V decision
```

```nodos
E1:
  titulo: Entrada 1
  texto: Su campo «anterior» es un valor fijo de ceros. Su huella se calcula sobre todo su contenido.
E2:
  concepto: auditoria
  seccion: 44-aislamiento-y-auditoria/03-auditoria-y-parada#detectar-cambios-encadenar-huellas
E3:
  titulo: Entrada 3
  texto: Depende de la 2, que depende de la 1. Cambiar una entrada antigua obliga a recalcular todas las siguientes.
U:
  titulo: Última huella
  texto: Resume todo el registro hasta ese momento.
F:
  titulo: Ancla
  texto: Una copia de la última huella en un lugar donde quien escribe el registro no puede modificar nada.
V:
  titulo: Verificar
  texto: Recalcula la cadena y comprueba que la huella del ancla sigue en ella. Sin ancla no puede ver un final cortado ni una cadena rehecha.
```

¿Qué se detecta? Son los resultados de la práctica:

| Manipulación | Solo la cadena | Cadena y ancla |
|---|---|---|
| Editar una entrada sin recalcular las demás | Sí | Sí |
| Borrar una intermedia sin recalcular | Sí | Sí |
| Cortar las últimas | **No** | Sí |
| Rehacer la cadena entera | **No** | Sí |

Conviene ser preciso con lo que esto ofrece:

- **Detecta, no impide.** Quien puede borrar el fichero lo borra. Impedirlo requiere permisos: un almacén donde el agente solo pueda añadir, o con retención que nadie pueda acortar.
- **Sin ancla externa, no vale contra quien controla el registro.** El algoritmo es público y puede recalcularlo todo.
- **El ancla protege lo anterior a ella.** Si se guarda cada hora, lo ocurrido desde la última copia se puede alterar sin que se note.
- **No dice si lo anotado era verdad.** Si el agente escribe una mentira, la cadena la conserva intacta. Por eso escribe el punto de control, no el modelo.

## Parar

Una **parada de emergencia** (*kill switch*) detiene el agente sin desplegar una versión nueva. OWASP la recomienda en ASI10 junto con la revocación de credenciales, para desactivar rápido un agente que se comporta mal.

| Nivel | Qué corta | Ejemplo |
|---|---|---|
| Ejecución | Una conversación | La E-2 de la práctica |
| Capacidad | Una herramienta en todas | Nadie crea devoluciones |
| Agente | Todo | Nara deja de atender y se deriva a una persona |
| Credencial | El acceso en el destino | Revocar la identidad de Nara en la API |

Cuatro requisitos:

1. **Se comprueba antes de cada acción**, no solo al empezar. Mejor también antes de cada llamada al modelo: si solo está en `autorizar`, como en la práctica, no corta a un modelo que pide herramientas inexistentes o con argumentos mal formados, porque esas llamadas se rechazan antes.
2. **No depende del modelo.** En la práctica lanza una excepción que sale del bucle. Si devolviera un error normal, el modelo lo leería y seguiría intentándolo hasta agotar los pasos.
3. **Ante la duda, para.** Si no se puede leer el estado de la parada, se actúa como si estuviera activada.
4. **Se ensaya.** Una parada que nadie ha probado no cuenta. Ponle una prueba mensual y mide cuánto tarda en hacer efecto.

Parar **no deshace**: lo ejecutado queda hecho y una llamada en curso puede terminar. Después hay que consultar la auditoría, ver qué quedó a medias y compensarlo.

## Una referencia legal

El Reglamento (UE) 2024/1689 pide, en su artículo 12, que los sistemas de **alto riesgo** permitan registrar sucesos de forma automática durante todo su ciclo de vida. El 14, sobre supervisión humana, incluye poder interrumpir el sistema con un botón de parada o un procedimiento similar. Los artículos 19 y 26 piden conservar los registros un tiempo adecuado, de al menos seis meses salvo que otra norma disponga otra cosa. Que Nara quede fuera o dentro depende de su uso, no de la tecnología. Sirve como lista de ideas aunque no te obligue. Esto no es asesoramiento jurídico.

Según el texto consolidado a 27 de julio de 2026, estas obligaciones se aplican desde el 2 de diciembre de 2027 a los sistemas del anexo III y desde el 2 de agosto de 2028 a los del anexo I.

> 🔎 **Investiga tú:** busca en EUR-Lex si hay un texto consolidado del documento 32024R1689 posterior a esa fecha y qué plazo de conservación fija, en tu caso, la normativa de protección de datos.

## Cómo decidir

| Situación | Registro |
|---|---|
| Agente interno de solo lectura | Trazas con retención suficiente |
| Mueve dinero o datos personales | Auditoría completa, encadenada, con ancla diaria |
| Varias organizaciones deben fiarse del registro | Firma digital o un tercero que custodie las anclas |

**Cuándo no encadenar:** si el almacén ya ofrece escritura única con retención y lo administra otro equipo. En ese caso usa esa función, que además impide el borrado.

**Error típico:** registrar las acciones permitidas y olvidar los rechazos. Veinte intentos fallidos de ver pedidos ajenos son la señal más clara de que alguien está probando.

## Puntos clave

- La auditoría responde quién, en nombre de quién, con qué permiso y con qué resultado.
- No se muestrea, y si no se puede escribir, la acción no se ejecuta.
- Una cadena de huellas detecta cambios; no los impide.
- Sin un ancla fuera, no se ven ni un final cortado ni una cadena rehecha.
- La parada se comprueba en cada acción y sale del bucle.
- Parar no deshace: después se reconstruye y se compensa.

## Referencias

- OWASP, [ASI10: Rogue Agents](https://genai.owasp.org/agentic-applications-2026/asi10-rogue-agents/) y [ASI09](https://genai.owasp.org/agentic-applications-2026/asi09-human-agent-trust-exploitation/), que recomiendan registros a prueba de manipulación, consultados el 2027-01-02.
- MCP, [herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools): los clientes deberían registrar el uso de herramientas para auditoría.
- Documentación de Python, [`hashlib`](https://docs.python.org/3/library/hashlib.html).
- Reglamento (UE) 2024/1689, artículos 12, 14, 19, 26 y 113, texto consolidado a 27 de julio de 2026 (número CELEX 02024R1689-20260727), consultado el 2027-01-02.
