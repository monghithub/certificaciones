# Cuándo y cómo revertir

## Objetivos de aprendizaje

- **3.4.3** Definir cuándo y cómo se revierte un cambio.

## Decidirlo antes

El canario va por el 25 % y los fallos suben del 4 al 7 %. Quien hizo el cambio cree que es casualidad. Otra persona propone esperar a mañana. Alguien ofrece un arreglo rápido. Mientras hablan, una de cada cuatro conversaciones sigue yendo a la versión dudosa.

La discusión se evita si el **criterio de reversión** está escrito antes de desplegar. Revertir debe ser lo normal cuando se cumple, no una acusación ni un fracaso. Según el capítulo sobre configuración del libro de Google, volver atrás mitiga una caída mucho antes que intentar un parche, y da más confianza: la versión anterior ya se sabe cómo se comporta.

## Un criterio con cinco partes

| Parte | Ejemplo para Nara |
|---|---|
| **Métrica** | Conversaciones no resueltas, según el evaluador |
| **Comparación** | Con el control del mismo periodo |
| **Umbral** | Empeora más de 1 punto, demostrado al 99 % |
| **Mínimo de datos** | 100 conversaciones en el canario |
| **Quién actúa** | El sistema, sin pedir permiso |

El criterio de la práctica es ese. «Demostrado» significa que la cota inferior del intervalo de confianza de la diferencia supera 1 punto.

**Ejemplo resuelto.** Canario: 24 fallos en 200 (12 %). Control: 152 en 3800 (4 %). La diferencia es de 8 puntos. Su error típico es √(0,12 × 0,88 / 200 + 0,04 × 0,96 / 3800) = 0,0232. La cota inferior al 99 %, con una cola, es 0,08 − 2,326 × 0,0232 = 0,026: como poco, 2,6 puntos peor. Supera el margen de 1 punto: se revierte.

¿Por qué no revertir en cuanto el canario va peor? Porque por azar irá peor la mitad de las veces aunque las dos versiones sean iguales. Y hay un detalle más: si se mira cada hora, hay muchas ocasiones de que el azar parezca un fallo. Por eso se exige un 99 % y no un 95 %, y además un margen de 1 punto. Con las dos cosas, en la práctica solo se revierte por error el 0,3 % de las versiones igual de buenas. Con el 99 % y sin margen sería en torno al 6 %: las más de 20 revisiones del despliegue multiplican el 1 % inicial.

La cota usa la fórmula clásica, que el módulo 24 desaconseja con pocos casos. Aquí se acepta porque se exige un mínimo de 100 conversaciones y porque la simulación mide cuántas veces se equivoca.

## No todo necesita estadística

Algunos fallos no se cuentan: basta uno.

```mermaid
flowchart TB
    S["📡 <b>Señal en la<br/>versión nueva</b>"] --> Q1{"🚨 <b>¿Hizo algo<br/>no permitido?</b>"}
    Q1 -->|"sí, una vez basta"| R["↩️ <b>Revertir ya</b>"]
    Q1 -->|"no"| Q2{"📉 <b>¿Empeora más del<br/>margen, demostrado?</b>"}
    Q2 -->|"sí"| R
    Q2 -->|"no"| Q3{"❓ <b>¿Hay dudas?</b><br/>coste, latencia, quejas"}
    Q3 -->|"sí"| P["⏸️ <b>Congelar</b><br/>ni ampliar ni revertir"]
    Q3 -->|"no"| A["⏫ <b>Ampliar</b>"]
    R --> D["🧹 <b>Revisar lo hecho</b><br/>acciones de esa versión"]
    class S dato
    class Q1,Q2,Q3 decision
    class R,D aviso
    class P proceso
    class A accion
```

```nodos
S:
  titulo: Señal
  texto: Siempre separada por versión. Una subida general puede venir de fuera y no del cambio.
Q1:
  titulo: Línea roja
  texto: Una devolución por encima del límite sin aprobación, datos de otro cliente en una respuesta o una herramienta que no le corresponde.
Q2:
  titulo: Criterio estadístico
  texto: Para tasas, como los casos no resueltos. Necesita un mínimo de datos y un margen.
Q3:
  titulo: Duda razonable
  texto: La métrica principal va bien, pero otra señal preocupa. Ampliar sería precipitado.
R:
  concepto: reversion
P:
  titulo: Congelar
  texto: Mantener el porcentaje mientras una persona lee conversaciones. Con una fecha límite, para no quedarse así.
A:
  titulo: Ampliar
  texto: Pasar al siguiente escalón y volver a medir desde cero.
D:
  titulo: Revisar lo hecho
  texto: Revertir detiene el daño, no lo repara. Hay que localizar y corregir lo que hizo esa versión.
```

| Señal | Automática | Qué hace |
|---|---|---|
| Acción no permitida | Sí | Revertir con un solo caso |
| Errores o casos no resueltos por encima del margen | Sí | Revertir |
| Coste por ejecución al doble | Sí | Revertir o cortar el gasto |
| p95 algo peor, calidad igual | No | Congelar y decidir |
| Quejas sueltas sobre el tono | No | Leer conversaciones |

## Cómo se revierte

Revertir debe ser **mover tráfico, no construir nada**. La versión anterior sigue desplegada, y una regla de reparto decide cuánto recibe cada una. Ponerla al 100 % tarda segundos. Si revertir exige compilar, aprobar y esperar a alguien, el plan no sirve de madrugada.

Se revierte la versión entera. Devolver solo las instrucciones y dejar el modelo nuevo crea una combinación que nadie ha evaluado.

Tres cosas complican la vuelta en un agente:

1. **Las ejecuciones en marcha.** Anthropic cuenta que, al desplegar, sus agentes pueden estar en cualquier punto del trabajo, y por eso mueven el tráfico poco a poco con las dos versiones funcionando a la vez. Para Nara: las conversaciones nuevas van a la versión estable. Las abiertas terminan en la suya, salvo que haya cruzado una línea roja; en ese caso se paran y pasan a una persona.
2. **El estado que dejó la versión nueva.** Si guardó puntos de control o memoria con otro formato, la antigua no sabrá leerlos. Primero se despliega una versión que **lee** los dos formatos; solo después, otra que **escribe** el nuevo.
3. **Los efectos.** Las devoluciones creadas siguen ahí. Con la versión anotada en cada acción, se listan y se revisan. Sin ella, hay que revisar todas.

## Ensayarlo

Un plan que no se ha probado es una suposición. Una vez al mes, en horario tranquilo, se revierte a propósito una versión sana y se mide el tiempo desde la decisión hasta que todo el tráfico está en la anterior. También se comprueba que las versiones antiguas funcionan: que su modelo no se ha retirado y que las herramientas siguen aceptando sus llamadas.

Fija hasta cuándo se puede volver. Pasado ese plazo, o tras un cambio de datos sin marcha atrás, la salida es una versión nueva corregida.

## Error típico: arreglar hacia delante bajo presión

El fallo parece evidente y la corrección, de una línea. Se despliega deprisa, sin evaluar, y trae otro problema. Ahora hay dos. Primero se vuelve a lo conocido; después, sin prisa, se corrige y se sigue el camino completo.

La excepción es que la versión anterior también tenga el problema, por ejemplo porque ha cambiado una dependencia. En ese caso, revertir no arregla nada: reduce el servicio o para el agente.

## Puntos clave

- El criterio se escribe antes de desplegar: métrica, comparación, umbral, mínimo de datos y quién actúa.
- Las líneas rojas revierten con un solo caso; las tasas necesitan un margen y una prueba estadística.
- Mirar muchas veces aumenta las falsas alarmas: exige más confianza.
- Revertir es mover tráfico a una versión que sigue desplegada, entera.
- Revertir no deshace lo hecho: localiza las acciones por versión y corrígelas.
- Ensaya la reversión y fija hasta cuándo es posible.

## Referencias

- Google SRE Workbook, [Configuration Design and Best Practices](https://sre.google/workbook/configuration-design/), sobre la vuelta atrás.
- Google SRE Workbook, [Canarying Releases](https://sre.google/workbook/canarying-releases/), evaluación y respuesta automática.
- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), despliegue con agentes en marcha.
- Temporal, [Worker Versioning](https://docs.temporal.io/worker-versioning): flujos que terminan en su versión y flujos que pasan a la nueva (consultado el 2027-01-02).
