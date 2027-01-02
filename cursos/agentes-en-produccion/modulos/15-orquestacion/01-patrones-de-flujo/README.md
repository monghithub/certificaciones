# Patrones de flujo

## Objetivos de aprendizaje

- **1.5.1** Aplicar los patrones de flujo: encadenar, enrutar, paralelizar y evaluar y corregir.

## De los nombres al código

**Orquestar** es decidir en qué orden se hacen las llamadas y cómo pasa la información de una a otra. Los patrones que describe Anthropic en *Building effective agents* ya se presentan en [Patrones de agentes](/c/informatica-basica/modulo/40-agentes-y-mcp/01-patrones-de-agentes), de Informática Básica. Esta lección se ocupa de lo que viene después: cómo se implementan, por dónde se rompen y cómo elegir.

Los cuatro tienen algo en común: **el código decide los pasos**. Son flujos, no agentes, y conservan sus ventajas: se prueban por partes y su coste se conoce.

```mermaid
flowchart TD
    subgraph E["⛓️ <b>Encadenar</b>"]
        E1["✨ <b>Extraer</b>"] --> E2{"🚦 <b>Puerta</b>"} --> E3["✨ <b>Redactar</b>"]
    end
    subgraph R["🔀 <b>Enrutar</b>"]
        R1{"🧭 <b>Clasificar</b>"} --> R2["📦 <b>Pedidos</b>"]
        R1 --> R3["↩️ <b>Devoluciones</b>"]
        R1 --> R4["🧑‍💼 <b>Dudoso</b><br/>a una persona"]
    end
    subgraph P["⚡ <b>Paralelizar</b>"]
        P1["✨ <b>Responder</b>"] --> P3["🧮 <b>Combinar</b>"]
        P2["✨ <b>Revisar tono</b>"] --> P3
    end
    subgraph C["🔁 <b>Evaluar y corregir</b>"]
        C1["✨ <b>Generar</b>"] --> C2{"📏 <b>¿Cumple?</b>"}
        C2 -->|"no, con motivo"| C1
    end
    class E1,E3,P1,P2,C1 gen
    class E2,R1,C2 decision
    class R2,R3,P3 proceso
    class R4 accion
    class E,R,P,C ia
```

```nodos
E:
  concepto: encadenado
E1:
  titulo: Extraer los datos
  texto: Primera llamada. Obtiene de la conversación el pedido, el motivo y lo que pide el cliente.
E2:
  titulo: Puerta
  texto: Código que comprueba la salida anterior. Si falta el pedido, se pregunta al cliente en lugar de seguir.
E3:
  titulo: Redactar
  texto: Segunda llamada. Solo recibe datos que ya han pasado la comprobación.
R:
  concepto: enrutado
R1:
  titulo: Clasificar
  texto: Un modelo, unas reglas o un clasificador clásico asignan la ruta con una lista cerrada.
R2:
  titulo: Ruta de pedidos
  texto: Instrucciones cortas y una sola herramienta de lectura.
R3:
  titulo: Ruta de devoluciones
  texto: Otras instrucciones y las herramientas que puede necesitar una devolución.
R4:
  titulo: Ruta para lo dudoso
  texto: Sin ella, los casos raros acaban en la ruta más parecida y se resuelven mal.
P:
  concepto: paralelizacion
P1:
  titulo: Responder
  texto: Una llamada prepara la respuesta al cliente.
P2:
  titulo: Revisar el tono
  texto: Otra llamada independiente examina el mensaje del cliente, por ejemplo para detectar una reclamación.
P3:
  titulo: Combinar
  texto: El código espera a las dos y aplica una regla. También decide qué hacer si una falla.
C:
  concepto: evaluador-corrector
C1:
  titulo: Generar
  texto: Produce un borrador. En las vueltas siguientes recibe el motivo del rechazo.
C2:
  titulo: ¿Cumple el criterio?
  texto: Lo decide el código cuando es posible, u otra llamada al modelo con un criterio concreto.
```

## Encadenar

Cada llamada trabaja con la salida de la anterior. Su valor está en la **puerta** (*gate*): código entre dos pasos que comprueba si tiene sentido seguir. Nara extrae los datos de una reclamación, el programa comprueba que el pedido existe y solo entonces se redacta la respuesta.

**Cómo se rompe:** un error del primer paso llega al último con aspecto de dato bueno. Sin puerta, tres llamadas al 95 % dan 0,95³ = 85,7 % de acierto, si los fallos son independientes. Cada puerta que detecta un error y repite solo ese paso corta la acumulación.

## Enrutar

Se clasifica la entrada y se envía a un tratamiento especializado. Cada ruta tiene instrucciones cortas y solo sus herramientas. En la práctica, separar tres tipos de consulta reduce de 1217 a 528 los tokens de una consulta de pedidos, contando la llamada que clasifica.

**Cómo se rompe:** una consulta mal clasificada llega a un especialista que no puede resolverla. Por eso hacen falta una ruta para lo dudoso y una manera de **devolver** el caso al clasificador. También hay mensajes con dos intenciones («¿dónde está mi pedido? y quiero devolver otro»): o se admiten varias rutas, o se atienden una detrás de otra.

Mide el clasificador por separado. Si acierta un 92 %, ese es el techo de todo lo que viene detrás.

## Paralelizar

Varias llamadas a la vez y un programa que combina. Por **secciones**, cada una hace una parte distinta. Por **votación**, todas hacen la misma y se compara el resultado.

La espera es la de la llamada más lenta, no la suma; el coste sí se suma. La votación solo ayuda si los errores son independientes. Con tres jueces que aciertan el 90 % por separado, la mayoría acierta un 97,2 %:

- Aciertan los tres: 0,9³ = 0,729.
- Aciertan dos: 3 × 0,9² × 0,1 = 0,243.
- Total: 0,972.

Con el mismo modelo y las mismas instrucciones, los errores **no** son independientes: se equivocará tres veces en el mismo caso difícil, y la mejora real será menor.

**Cómo se rompe:** falta decidir qué pasa si una llamada falla o tarda demasiado. Define de antemano cuáles son imprescindibles.

## Evaluar y corregir

Una llamada genera y otra parte del sistema evalúa; si no cumple, se repite con el motivo. Siempre con un máximo de intentos:

```python
borrador = generar(datos)
for _ in range(2):
    motivo = revisar(borrador)     # None si cumple
    if motivo is None:
        return borrador
    borrador = generar(datos, corregir=motivo)
return borrador if revisar(borrador) is None else pasar_a_una_persona(datos)
```

Lo que se pueda comprobar con código, compruébalo con código: que el borrador cite el pedido correcto o no prometa un plazo. Deja el modelo para lo que requiere juicio, como el tono.

**Cómo se rompe:** con un criterio vago («que sea mejor»), el evaluador encuentra siempre algo que cambiar, y cada vuelta cuesta sin mejorar. Anthropic da dos señales de que el patrón encaja: que la respuesta mejore cuando una persona explica qué falla, y que un modelo sea capaz de dar esa explicación.

## Cómo elegir

| Situación | Patrón | Si no encaja |
|---|---|---|
| Pasos fijos y comprobables entre sí | Encadenar, con puertas | Una llamada, si los pasos son triviales |
| Tipos de entrada bien diferenciados | Enrutar | Un agente, si los tipos se mezclan en casi todas |
| Partes independientes y prisa | Paralelizar por secciones | Encadenar, si una depende de otra |
| Decisión delicada, con errores independientes | Votación | Una sola comprobación con código |
| Criterio claro y mejora medible | Evaluar y corregir | Generar una vez y traspasar los casos malos |

Se combinan con naturalidad: Nara enruta, y la ruta de devoluciones encadena dos pasos con una puerta en medio. Añade un patrón cada vez y mide si mejora.

## Error típico

**Encadenar llamadas al modelo para tareas que hace el código.** Una llamada para extraer la fecha, otra para calcular los días y otra para compararlos con el plazo. Las dos últimas son una resta y una comparación: en código son exactas, gratuitas e inmediatas.

## Puntos clave

- En los cuatro patrones, los pasos los decide el código.
- Encadenar necesita puertas que detengan los errores antes del paso siguiente.
- Enrutar abarata y especializa, pero el acierto del clasificador es el techo del resto.
- Paralelizar reduce la espera, no el coste; votar solo ayuda si los errores son independientes.
- Evaluar y corregir exige un criterio concreto y un máximo de intentos.
- Prevé en cada patrón qué ocurre cuando una pieza falla.

## Referencias

- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), consultado el 2027-01-02.
