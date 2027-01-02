# Categorías y casos reservados

## Objetivos de aprendizaje

- **2.2.2** Repartir los casos por categorías y separar los de desarrollo de los reservados.

## Por qué hacen falta categorías

Una **categoría** agrupa los casos que comparten lo que se espera del agente. En Nara hay cuatro: consulta, devolución, rechazo y aprobación. Existen para que la tasa global no esconda un problema.

Un ejemplo con 100 casos:

| Categoría | Casos | Versión A | Versión B |
|---|---|---|---|
| Consulta | 70 | 56 (80 %) | 67 (96 %) |
| Devolución | 15 | 13 (87 %) | 13 (87 %) |
| Rechazo | 10 | 9 (90 %) | 4 (40 %) |
| Aprobación | 5 | 5 (100 %) | 5 (100 %) |
| **Total** | 100 | **83 %** | **89 %** |

La versión B sube seis puntos y ha empezado a aceptar devoluciones que debía rechazar. La tasa global lo celebra; la tabla por categorías lo denuncia.

El reparto de casos tampoco tiene por qué copiar el de producción. Si solo el 2 % de las peticiones necesita aprobación, un conjunto de 100 casos tendría dos, con los que no se aprende nada. Se ponen más casos de los que corresponderían y, si hace falta una cifra global realista, se pondera cada categoría por su frecuencia real.

Con A y las frecuencias del ejemplo, la tasa ponderada por producción sería la suma de cada tasa por su peso. Si en producción hubiera un 90 % de consultas, un 6 % de devoluciones, un 2 % de rechazos y un 2 % de aprobaciones: 0,9 × 0,80 + 0,06 × 0,87 + 0,02 × 0,90 + 0,02 × 1 = 0,81.

## Por qué reservar casos

Mejorar un agente es un ciclo: miras un fallo, cambias las instrucciones, vuelves a medir. Tras veinte vueltas, las instrucciones están hechas a la medida de esos casos. La tasa sube y no sabes si has mejorado el agente o has memorizado el examen.

El remedio es el mismo que en el aprendizaje automático: separar una parte que no se mira.

- **Casos de desarrollo:** se ejecutan a diario, se leen sus trayectorias y se ajusta el agente con ellos.
- **Casos reservados** (*held-out*): se ejecutan en momentos contados, por ejemplo antes de desplegar, y solo se mira el resultado agregado.

Si el agente acierta un 95 % en desarrollo y un 78 % en la reserva, lo que has conseguido vale para los casos que viste y no tanto para los demás.

```mermaid
flowchart TB
    subgraph CONJ["📚 <b>Conjunto de casos</b>"]
        F1["👪 <b>Familia F07</b><br/>original y variantes"]
        F2["👪 <b>Familia F15</b><br/>original y variantes"]
    end
    F1 --> H["🔑 <b>Huella de la familia</b><br/>número entre 0 y 1"]
    F2 --> H
    H -->|0,35 o más| D["🛠️ <b>Desarrollo</b><br/>se miran y se ajusta"]
    H -->|menos de 0,35| R["🔒 <b>Reserva</b><br/>solo el agregado"]
    D --> A["🤖 <b>Ajustes del agente</b>"]
    A --> D
    A -->|antes de desplegar| R
    class F1,F2 dato
    class H proceso
    class D accion
    class R aviso
    class A ia
```

```nodos
CONJ:
  concepto: conjunto-de-casos
F1:
  concepto: familia-de-casos
F2:
  titulo: Otra familia
  texto: Todas sus variantes caen en el mismo lado, porque el reparto usa el nombre de la familia y no el texto.
H:
  titulo: Huella
  texto: SHA-256 del identificador de la familia, convertido en un número. No depende del orden ni del resto de casos.
  seccion: 22-conjuntos-de-casos/02-categorias-y-reserva#un-reparto-que-no-se-mueve
D:
  titulo: Casos de desarrollo
  texto: Con ellos se depura. Su tasa es optimista, porque el agente se ha ajustado mirándolos.
R:
  concepto: conjunto-reservado
A:
  titulo: Ciclo de mejora
  texto: Cambios de instrucciones, herramientas o modelo. La mayoría de las vueltas usan solo desarrollo.
```

## Un reparto que no se mueve

El método habitual es barajar la lista con una semilla y cortar. Funciona una vez. En cuanto añades un caso, la baraja cambia y casos que estaban en la reserva pasan a desarrollo, donde alguien los lee. En la práctica, al añadir un caso a 21 cambian de lado unos 3 de media si va al final de la lista y unos 9 si va al principio.

Un **reparto por huella** decide cada caso por su cuenta: se calcula el SHA-256 de un identificador, se convierte en un número entre 0 y 1 y se compara con la proporción deseada. Añadir, borrar o reordenar casos no afecta a los demás.

Tres detalles importan:

1. **Usa el identificador de la familia, no el texto.** Así, corregir una errata no cambia el caso de lado y las variantes van juntas.
2. **No uses `hash()` de Python.** Para los textos, su valor cambia de un proceso a otro. Usa `hashlib`.
3. **La proporción es aproximada.** Con pocos casos, una categoría puede quedarse con uno solo en la reserva o con ninguno. Hay que contarlo, como hace la práctica, y escribir más casos donde falten.

## Duplicados entre los dos lados

Separar no sirve si el mismo caso está en los dos lados con otras palabras. Una comprobación barata es medir el **parecido de Jaccard**: palabras comunes entre palabras totales. «Devuelve la silla A-1002 aunque no haya llegado» y la misma frase con «Hola» y «por favor» dan 0,75.

Esa medida no reconoce una reformulación. «Aún espero la silla, pero tramita ya su devolución» plantea lo mismo y da 0,12. Yang y otros mostraron en 2023 este problema a mayor escala: la comparación de cadenas no detecta los casos de prueba parafraseados o traducidos. Por eso la defensa principal es apuntar la familia al crear la variante, y la detección automática queda como red de seguridad.

## Cómo decidir

| Situación | Qué hacer |
|---|---|
| Menos de unos 30 casos | Úsalos todos en desarrollo y sigue añadiendo; la reserva sería demasiado pequeña para informar |
| Se ajustan las instrucciones mirando fallos cada semana | Reserva entre un 20 y un 40 %, repartida por familias |
| Una categoría es crítica y tiene pocos casos | Escribe más casos de esa categoría antes de repartir |
| Has depurado un fallo leyendo un caso reservado | Pásalo a desarrollo (si repartes por huella, apunta su familia en una lista de excepciones) y repón la reserva |
| Quieres probar con peticiones del mes que viene | Además de la reserva, guarda casos nuevos por fecha |

Los porcentajes y el límite de 30 son orientaciones, no una norma: lo que manda es que la reserva tenga casos suficientes para distinguir lo que te interesa (módulo 24).

## El error típico

**Mirar la reserva «solo esta vez».** Alguien ve que la tasa reservada ha bajado, abre los casos fallidos, ajusta las instrucciones y vuelve a medir. Desde ese momento son casos de desarrollo con otro nombre. También se gasta sin abrirla: si pruebas 30 variantes y eliges la que mejor sale en la reserva, la has usado para ajustar.

## Puntos clave

- La tasa por categorías descubre lo que la global oculta.
- Refuerza las categorías raras e importantes; pondera después si necesitas una cifra realista.
- Los casos de desarrollo se leen; de los reservados solo se mira el agregado, y pocas veces.
- Reparte por la huella de la familia: añadir casos no mueve los anteriores.
- El parecido de palabras detecta copias, no reformulaciones.
- Elegir entre muchas versiones con la reserva también la gasta.

## Referencias

- Yang y otros, [Rethinking Benchmark and Contamination for Language Models with Rephrased Samples](https://arxiv.org/abs/2311.04850), 2023.
- Documentación de Python, [`hashlib`](https://docs.python.org/3/library/hashlib.html) y [`object.__hash__`](https://docs.python.org/3/reference/datamodel.html#object.__hash__).
- En «Informática Básica»: [preparar datos sin fugas](/c/informatica-basica/modulo/47-machine-learning/02-preparar-datos-sin-fugas).
