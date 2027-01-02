# Cuándo no compensan varios agentes

## Objetivos de aprendizaje

- **1.5.3** Decidir cuándo un sistema de varios agentes no compensa.

## Lo que se paga

Dividir el trabajo entre varios agentes añade cuatro costes que con uno solo no existen: **repetir** instrucciones y herramientas en cada trabajador, **coordinar** (planificar, encargar y unir), **perder información** en cada traspaso y **depurar** varias ejecuciones entrelazadas en lugar de una.

Hay datos publicados sobre los dos lados de la balanza. Conviene leerlos con su contexto:

- En la evaluación interna de Anthropic sobre tareas de investigación, su sistema con un agente principal y varios subagentes superó en un 90,2 % al agente único. En el mismo artículo cuenta que sus agentes gastan unas 4 veces más tokens que una conversación, y los sistemas multiagente, unas 15 veces más. Son cifras de un proveedor, de sus modelos de 2025 y de tareas de búsqueda muy amplias.
- El estudio *Why Do Multi-Agent LLM Systems Fail?* (2025) señala que en las pruebas habituales la mejora de estos sistemas suele ser mínima. A partir de trazas de varios sistemas, clasifica 14 modos de fallo en tres grupos: **diseño del sistema**, **falta de coordinación entre agentes** y **verificación de la tarea**.

Las dos cosas son compatibles: ayudan en un tipo concreto de tarea y estorban en muchas otras.

## Un ejemplo con números

La [práctica](/c/agentes-en-produccion/modulo/15-orquestacion/04-practica) revisa expedientes con un solo agente y con un orquestador. El modelo es simulado, así que solo se comparan consumo y tamaño del contexto, no la calidad:

| Tarea | Un agente, de uno en uno | Un agente, todo en un paso | Orquestador |
|---|---|---|---|
| 2 expedientes cortos | 819 tokens | 541 | 975 |
| 10 expedientes cortos | 10 075 | 1807 | 4547 |
| 10 expedientes largos | 114 575 | 20 807 | 23 547 |
| Contexto máximo, 10 largos | 20 685 | 20 564 | 2160 |

Tres lecturas:

1. Con dos expedientes, el orquestador es la opción más cara.
2. Con diez, parece mucho mejor que el agente que lee de uno en uno, porque este reenvía todo lo leído en cada vuelta. Pero la comparación justa es con el agente que pide los diez **a la vez**, y ese gasta menos.
3. Con expedientes largos, el consumo es parecido y la diferencia está en la última fila: el agente único necesita una ventana de más de 20 000 tokens, y el orquestador trabaja con algo más de 2000. **Ahí** empieza a tener sentido.

## Señales en contra y qué hacer en su lugar

| Señal | Alternativa |
|---|---|
| Todo cabe con holgura en una ventana | Un agente que pida varias herramientas en el mismo paso |
| Cada parte depende de la anterior | Un agente, o un encadenado con puertas |
| Las partes se conocen de antemano | Paralelizar desde el código, sin orquestador |
| El problema es que hay demasiadas instrucciones | Enrutar a un especialista; solo trabaja uno |
| Varias partes modifican lo mismo | Un solo agente que escriba |
| La tarea vale poco por unidad | Un flujo, o una llamada única |
| Un agente solo falla por malas herramientas | Arreglar las herramientas (módulo 13) |

Anthropic coincide en varias: desaconseja estos sistemas, a día de ese artículo, cuando todos los agentes necesitan el mismo contexto o hay muchas dependencias entre ellos.

```mermaid
flowchart TD
    A{"🪟 <b>¿Cabe en</b><br/>un contexto?"}
    B{"🧩 <b>¿Se divide en partes</b><br/>independientes?"}
    C{"📋 <b>¿Se conocen</b><br/>de antemano?"}
    D{"💶 <b>¿El valor paga</b><br/>el coste medido?"}
    U["🤖 <b>Un agente</b><br/>herramientas en paralelo"]
    R["🗒️ <b>Un agente</b><br/>con notas y reducción"]
    P["⚡ <b>Paralelizar</b><br/>desde el código"]
    O["🧭 <b>Orquestador</b><br/>y trabajadores"]
    X["✂️ <b>Reducir</b><br/>la tarea"]
    A -->|"sí"| U
    A -->|"no"| B
    B -->|"no"| R
    B -->|"sí"| C
    C -->|"sí"| P
    C -->|"no"| D
    D -->|"sí"| O
    D -->|"no"| X
    class A,B,C,D decision
    class U,R,O ia
    class P proceso
    class X accion
```

```nodos
A:
  titulo: ¿Cabe en un contexto?
  texto: Con margen y sin perder calidad. Si cabe, repartir añade costes sin resolver nada.
B:
  titulo: ¿Se divide en partes independientes?
  texto: Una parte es independiente si se puede hacer sin conocer el resultado de las demás.
C:
  titulo: ¿Se conocen de antemano?
  texto: Si el código puede enumerar las partes, no hace falta un modelo que las decida.
D:
  titulo: ¿El valor paga el coste medido?
  texto: Se compara con la mejor versión de un solo agente, con los mismos casos.
U:
  concepto: agente
R:
  titulo: Un agente con notas y reducción
  texto: Trabaja por fases, guarda notas y vacía resultados antiguos.
  seccion: 14-contexto-y-memoria/02-reducir-el-historial#cuatro-formas-de-reducir
P:
  concepto: paralelizacion
O:
  concepto: orquestador
X:
  titulo: Reducir la tarea
  texto: Menos expedientes, una muestra o un informe menos frecuente pueden bastar.
```

## Antes de dividir, mejora el agente único

Muchos sistemas de varios agentes nacen porque el primero no funcionaba. Repasa esta lista antes:

1. ¿Pide en paralelo las herramientas que no dependen entre sí?
2. ¿Devuelven las herramientas solo lo necesario?
3. ¿Hay una herramienta que resuelva en código lo que ahora son cinco lecturas?
4. ¿Se reduce el historial, o se arrastra todo?
5. ¿Están claras las instrucciones, o intentan cubrir tres trabajos distintos? Si es lo último, enruta.

La tercera es a menudo la decisiva. «¿Qué proveedores dan más problemas?» puede ser una consulta que agrupa y cuenta. Es exacta, inmediata y no necesita ningún agente que lea expedientes; quizá solo uno que explique el resultado.

## Cómo decidirlo con datos

Compara tres cosas con los mismos casos: la **mejor** versión de un agente único, la versión con varios y, si existe, la versión en código. Mide acierto, tokens, espera y contexto máximo. Exige una mejora fijada de antemano, por ejemplo «al menos 10 puntos más de acierto por el triple de coste como máximo», y repite cada caso, porque estos sistemas varían mucho entre ejecuciones. Cómo hacerlo con rigor es el tema del bloque 2.

Si al final compensa, empieza con dos trabajadores y un solo nivel.

## Error típico

**Añadir un agente revisor para arreglar a otro que falla.** Parece una mejora barata, pero si ambos usan el mismo modelo y la misma información, es probable que compartan el punto ciego: el revisor aprueba el error y el coste se duplica. Una comprobación con código, como que el importe coincida con el del pedido, detecta más por menos. Si hace falta un modelo que revise, dale un criterio concreto y mide cuántos errores detecta.

## Puntos clave

- Varios agentes añaden repetición, coordinación, pérdida de información y depuración más difícil.
- Encajan en tareas amplias, con partes independientes, que no caben en un contexto y cuyo valor lo justifica.
- Compara con el mejor agente único, no con el primero que hiciste.
- Pedir varias herramientas en el mismo paso suele ser la mejora más barata.
- Las cifras publicadas dependen de la tarea y de los modelos: mide las tuyas.
- Si las partes se conocen, paraleliza desde el código; si sobran instrucciones, enruta.

## Referencias

- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), consultado el 2027-01-02.
- Cemri y otros, [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), 2025.
