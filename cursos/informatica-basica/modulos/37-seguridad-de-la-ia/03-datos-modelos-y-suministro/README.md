# Datos, modelos y cadena de suministro

## Objetivos de aprendizaje

- **3.1** Distinguir el envenenamiento de datos del de modelos.
- **3.2** Reconocer los riesgos de la cadena de suministro de un sistema de IA.
- **3.3** Proteger la recuperación de un sistema RAG.
- **3.4** Evitar la fuga de información sensible.

## Envenenamiento

- **De datos**: se manipulan los datos de entrenamiento, de ajuste o los documentos que se recuperan.
- **De modelos**: se altera el propio modelo, por ejemplo para que se comporte mal solo ante una señal (una puerta trasera).

Es difícil de detectar porque el modelo funciona bien en casi todo. Ayudan conocer el **origen** de los datos, revisar los cambios y evaluar el modelo con casos propios antes de desplegarlo.

## Cadena de suministro

Un sistema de IA depende de más piezas que el software clásico:

```mermaid
flowchart LR
    M["<b>Modelo</b><br/>pesos descargados"]
    D["<b>Datos</b><br/>ajuste y documentos"]
    L["<b>Bibliotecas</b>"]
    S["<b>Servidores MCP</b><br/>y complementos"]
    A["<b>Aplicación</b>"]
    M --> A
    D --> A
    L --> A
    S --> A
    class M,D dato
    class L componente
    class S servicio
    class A idea
    class A foco
```

```nodos
M:
  titulo: Modelo
  texto: Comprueba la fuente, la licencia y la integridad. Los formatos que ejecutan código al cargarse (como pickle) son un riesgo; safetensors guarda solo datos.
D:
  titulo: Datos
  texto: De dónde vienen, quién puede cambiarlos y con qué revisión.
L:
  titulo: Bibliotecas
  texto: Las mismas precauciones que en cualquier proyecto, con versiones fijadas y análisis de vulnerabilidades.
S:
  titulo: Servidores MCP y complementos
  texto: Código de terceros con acceso a tus datos. Instala solo los que necesites, de fuentes conocidas.
A:
  titulo: Aplicación
  texto: Hereda los riesgos de todas las piezas. Un inventario de componentes permite saber qué hay que revisar.
```

| Pieza | Qué comprobar |
|---|---|
| Modelo | Origen, licencia, integridad y formato seguro |
| Datos | Procedencia y quién puede modificarlos |
| Bibliotecas | Versiones fijadas y vulnerabilidades |
| Servidores MCP | Quién los publica, qué ejecutan y con qué permisos |

## Proteger la recuperación

En un sistema RAG, los documentos son **entrada no fiable** y el almacén de vectores es **una base de datos con información sensible**:

- **Control de acceso por documento** en la búsqueda, con los permisos de quien pregunta. No basta con pedir al modelo que no cuente algo.
- **Separar** los datos de cada cliente.
- **Revisar** quién puede añadir documentos.

## Evitar fugas

- No pongas **secretos** en las instrucciones del sistema: pueden extraerse (*Hidden Context Exposure*).
- Envía al modelo **solo los datos necesarios**, anonimizados si es posible.
- Cuida los **registros**: guardan lo que escriben los usuarios.
- Filtra la salida en busca de datos personales o secretos.

## Puntos clave

- El envenenamiento puede afectar a datos o a modelos y pasa desapercibido.
- La cadena de suministro incluye modelos, datos, bibliotecas y servidores MCP.
- Prefiere formatos de modelo que no ejecutan código al cargarse.
- El control de acceso en RAG va en la búsqueda, no en el *prompt*.
- Las instrucciones del sistema no son un lugar para secretos.

## Referencias

- OWASP, [Top 10 para LLM 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) (LLM02, LLM04, LLM05, LLM08 y LLM09).
- MITRE, [datos de ATLAS](https://github.com/mitre-atlas/atlas-data).
