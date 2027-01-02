# Orquestador y trabajadores

## Objetivos de aprendizaje

- **1.5.2** Coordinar varios agentes con un orquestador y trabajadores.

## Cuando el reparto no se puede programar

El equipo de Tienda Alameda pide: «Revisa las reclamaciones de la semana y dime qué proveedores dan más problemas». Hay que leer decenas de expedientes, y cuáles consultar depende de lo que aparezca. No hay una lista fija de partes que lanzar en paralelo.

Un **orquestador** (*orchestrator*) es un modelo que divide la tarea según la entrada, encarga cada parte a un **trabajador** (*worker*) y une los resultados. La diferencia con paralelizar está en quién decide las partes: allí el código, aquí el modelo. Cuando los trabajadores son a su vez agentes, con su propio bucle y sus herramientas, se habla de un **sistema multiagente** (*multi-agent system*).

Su principal ventaja es el **contexto separado**. Cada trabajador lee sus expedientes en una ventana propia y devuelve solo la conclusión. El orquestador no ve los documentos, y su ventana no se llena.

```mermaid
flowchart TD
    T["💬 <b>Tarea</b><br/>reclamaciones de la semana"] --> O["🧭 <b>Orquestador</b><br/>divide y encarga"]
    O -->|"encargo 1"| W1
    O -->|"encargo 2"| W2
    subgraph G["👷 <b>Trabajadores</b>: contexto propio"]
        W1["🤖 <b>Proveedor A</b><br/>lee 12 expedientes"]
        W2["🤖 <b>Proveedor B</b><br/>lee 9 expedientes"]
    end
    W1 -->|"conclusión breve"| S["🧮 <b>Comprobar y unir</b><br/>¿falta algo?"]
    W2 -->|"conclusión breve"| S
    S -->|"hueco detectado"| O
    S --> I["📄 <b>Informe</b>"]
    class T,I dato
    class O,W1,W2 ia
    class S decision
    class G proceso
```

```nodos
T:
  titulo: La tarea
  texto: Amplia y abierta. No se sabe de antemano en cuántas partes se divide.
O:
  concepto: orquestador
G:
  concepto: sistema-multiagente
W1:
  titulo: Trabajador del proveedor A
  texto: Tiene su encargo, sus herramientas y su presupuesto. No ve la conversación general ni el trabajo de los demás.
W2:
  titulo: Trabajador del proveedor B
  texto: Trabaja a la vez que el otro. Si necesitara sus resultados, el reparto estaría mal hecho.
S:
  titulo: Comprobar y unir
  texto: Se revisa que estén todas las partes y que no se contradigan, antes de redactar.
I:
  titulo: Informe
  texto: Incluye las conclusiones y las referencias a los expedientes, para poder comprobarlas.
```

## El encargo es la pieza crítica

Un trabajador solo sabe lo que dice su encargo. Anthropic cuenta, sobre su sistema de investigación, que con instrucciones breves y vagas varios agentes repetían las mismas búsquedas o interpretaban mal la tarea. Según ese artículo, cada encargo necesita un objetivo, un formato de salida, indicaciones sobre herramientas y fuentes, y unos límites claros.

| Parte | Encargo pobre | Encargo útil |
|---|---|---|
| Objetivo | «Mira el proveedor A» | «Cuenta las reclamaciones del proveedor A de esta semana, por motivo» |
| Límites | — | «Solo expedientes cerrados. El proveedor B lo revisa otro trabajador» |
| Herramientas | — | «Usa `buscar_expedientes`; no consultes pedidos» |
| Formato | «Dime qué ves» | JSON con `motivo`, `total` y `expedientes` |
| Presupuesto | — | «Como máximo 8 llamadas; si no basta, devuelve lo que tengas y dilo» |

El encargo es una **salida estructurada** del orquestador. Valídala con código antes de lanzar nada: que no haya dos encargos iguales, que no falte ningún proveedor y que no se supere el número máximo de trabajadores.

## Los resultados también tienen contrato

El trabajador devuelve conclusiones, no su historial. Tres campos evitan muchos problemas:

- `estado`: `completo`, `parcial` o `fallido`. Un resultado parcial que no se declara como tal se convierte en una conclusión falsa.
- `resultado`: los datos en el formato pedido.
- `evidencia`: los identificadores en los que se basa, para poder comprobarlos.

Si la salida es larga, como un informe o una tabla, el trabajador puede guardarla y devolver solo la referencia. Anthropic lo recomienda para que la información no se degrade al pasar de un agente a otro, como en el teléfono escacharrado.

## Coordinar en el código

El modelo decide **qué** partes hay. El código controla **cómo** se ejecutan:

1. **Límite de trabajadores** por tarea, y de niveles: un trabajador no crea otros, salvo que esté previsto.
2. **Presupuesto total**, repartido entre ellos. Diez trabajadores con 5000 tokens cada uno son 50 000.
3. **Plazo por trabajador.** Uno lento no debe bloquear al resto.
4. **Política de fallos:** repetir ese encargo una vez, o continuar e indicar en el informe qué falta.
5. **Una sola mano para escribir.** Si varios trabajadores modifican lo mismo, habrá conflictos. Que propongan, y que aplique el cambio un único punto del código.

También conviene ajustar el esfuerzo a la tarea. Anthropic incluyó en sus instrucciones reglas de escala, porque las primeras versiones lanzaban decenas de agentes para consultas sencillas.

## Trabajadores dentro y fuera de tu sistema

Mientras todos los agentes son tuyos, un trabajador es una función: el orquestador la llama y recibe un resultado. No hace falta un protocolo.

Si el otro agente pertenece a otro equipo o a otra empresa, por ejemplo el de un transportista, sí hace falta acordar cómo se descubre, cómo se le encarga algo y cómo se siguen las tareas largas. Para eso existe **A2A** (*Agent2Agent*), un protocolo abierto. Un agente publica una **tarjeta** (*Agent Card*), un documento JSON con su identidad, sus capacidades, su dirección y los requisitos de autenticación. La documentación de A2A lo distingue así de MCP: MCP conecta un agente con sus herramientas, y A2A, con otros agentes.

| Situación | Cómo conectar |
|---|---|
| Trabajadores en tu propio código | Llamada a una función, con su contrato |
| Herramientas y datos de otros sistemas | MCP |
| Agente de otra organización, con tareas largas y diálogo | A2A |
| Servicio de otro equipo con entradas y salidas fijas | Una API normal o una herramienta |

## Error típico

**Repartir por cargos en lugar de por información.** «Agente analista», «agente redactor» y «agente revisor» parecen un equipo, pero cada traspaso pierde contexto: el redactor no sabe qué descartó el analista. Divide donde la información se pueda separar, como expedientes distintos o proveedores distintos. Si dos partes necesitan saber lo mismo, es una sola parte.

## Puntos clave

- El orquestador decide las partes según la entrada; en la paralelización las decide el código.
- La ventaja principal es que cada trabajador usa su propio contexto y devuelve una conclusión breve.
- Un encargo lleva objetivo, límites, herramientas, formato y presupuesto.
- El resultado declara si es completo, parcial o fallido, y aporta evidencia.
- El código controla el número de trabajadores, el gasto, los plazos y quién escribe.
- Divide por información separable, no por cargos.

## Referencias

- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), consultado el 2027-01-02.
- A2A Protocol, [A2A and MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/) y [especificación](https://a2a-protocol.org/latest/specification/), consultadas el 2027-01-02.
- En «Informática Básica»: [Arquitectura de MCP](/c/informatica-basica/modulo/40-agentes-y-mcp/02-arquitectura-de-mcp).
