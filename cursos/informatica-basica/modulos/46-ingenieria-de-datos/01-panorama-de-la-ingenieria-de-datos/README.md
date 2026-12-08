# Panorama de la ingeniería de datos

## Objetivos de aprendizaje

- **1.1** Distinguir una carga de trabajo OLTP de una OLAP y explicar por qué no conviene analizar sobre la base de datos de la aplicación.
- **1.2** Elegir entre ETL y ELT según dónde se transforman los datos.
- **1.3** Elegir entre procesamiento por lotes y *streaming* según la latencia que se necesita.
- **1.4** Distinguir almacén de datos, lago de datos y *lakehouse*.

Todo el tema trabaja sobre las ventas de una tienda, con un laboratorio ejecutado en Python 3.15.2 con DuckDB 2.0.1, Polars 2.1.0, pyarrow 26.0.1, dbt-core 1.12.7 con dbt-duckdb 1.11.1 y Dagster 1.13.31.

## Qué hace un ingeniero de datos

La aplicación de la tienda guarda cada pedido en su base de datos. Esa base está pensada para que la aplicación funcione: dar de alta un pedido, cambiar su estado, enseñar el carrito. Pero negocio pregunta otras cosas: «¿cuánto vendimos en marzo por ciudad?», «¿qué clientes han dejado de comprar?».

El **ingeniero de datos** construye el camino entre las dos cosas: un ***pipeline*** (tubería de datos) que **extrae** los datos de las fuentes, los **lleva** a un sistema pensado para analizar, los **transforma** en tablas limpias y fáciles de consultar, y vigila que lleguen **a tiempo y correctos**.

```mermaid
flowchart LR
    F["<b>Fuentes</b><br/>BD de la aplicación, ficheros, eventos"]
    I["<b>Ingesta</b><br/>extraer y cargar"]
    A["<b>Almacenamiento analítico</b><br/>almacén, lago o lakehouse"]
    T["<b>Transformación</b><br/>SQL y dbt"]
    C["<b>Consumo</b><br/>informes, cuadros de mando, ML"]
    O["<b>Orquestación y calidad</b><br/>cuándo, en qué orden, con qué pruebas"]
    F --> I --> A --> T --> C
    O -.-> I
    O -.-> T
    class F actor
    class I,T proceso
    class A dato
    class C servicio
    class O componente
    class A,T foco
```

```nodos
F:
  concepto: oltp
I:
  titulo: Ingesta
  texto: Copia los datos de las fuentes al almacenamiento analítico, por lotes o como flujo continuo de eventos.
  seccion: 46-ingenieria-de-datos/01-panorama-de-la-ingenieria-de-datos#lotes-o-streaming
A:
  concepto: almacen-de-datos
T:
  concepto: dbt
  seccion: 46-ingenieria-de-datos/04-transformar-con-dbt
C:
  concepto: olap
O:
  titulo: Orquestación y calidad
  texto: Un orquestador ejecuta los pasos en orden, reintenta los que fallan y comprueba que los datos sean frescos, completos y válidos.
  seccion: 46-ingenieria-de-datos/05-orquestacion-y-calidad
```

Las lecciones siguen ese camino: formatos de almacenamiento (2), modelado de las tablas analíticas (3), transformación con dbt (4) y orquestación y calidad (5).

## OLTP y OLAP

Son dos formas de usar una base de datos, y piden diseños opuestos:

| | OLTP (*online transaction processing*) | OLAP (*online analytical processing*) |
|---|---|---|
| Quién la usa | La aplicación | Analistas, informes, modelos de ML |
| Consulta típica | «Dame el pedido 4711» | «Suma las ventas de marzo por ciudad» |
| Filas por consulta | Una o pocas, por clave | Millones, recorridas |
| Columnas por consulta | Casi todas las de la fila | Pocas de muchas |
| Escrituras | Muchas y pequeñas, concurrentes | Cargas grandes y periódicas |
| Modelo | Normalizado, en tercera forma normal (tema *SQL y modelado relacional*) | Desnormalizado: modelo en estrella (lección 3) |
| Almacenamiento | Por filas (PostgreSQL, MySQL) | Por columnas (DuckDB, BigQuery, Snowflake, ClickHouse) |

Lanzar la consulta analítica sobre la base de la aplicación tiene dos problemas. El primero es de **rendimiento**: recorrer millones de filas compite con los pedidos que se están registrando. El segundo es de **forma**: el modelo normalizado obliga a unir muchas tablas, y la historia se pierde, porque si un cliente cambia de ciudad la aplicación sobrescribe la fila. Fowler llama ***reporting database*** a la solución básica: una base aparte, con su propio esquema, alimentada desde la operativa.

| Situación | Opción |
|---|---|
| Un informe pequeño, pocas filas, poca frecuencia | Una réplica de lectura de la base OLTP puede bastar |
| Agregados sobre millones de filas o historia de cambios | Copiar a un sistema OLAP y modelar para analizar |
| Datos de varias aplicaciones que hay que cruzar | Un almacén o lago común |

## ETL y ELT

Las dos siglas describen el orden de los mismos tres pasos: **extraer** (*extract*), **transformar** (*transform*) y **cargar** (*load*).

- **ETL:** se transforma **antes** de cargar, en un servidor intermedio. Era lo habitual cuando el almacén era caro y solo debía recibir datos ya limpios.
- **ELT:** se carga el dato **en bruto** y se transforma **dentro** del sistema analítico, normalmente con SQL. Es lo habitual desde que los almacenes en la nube y los motores columnares hacen barato guardar y procesar mucho.

```mermaid
flowchart LR
    subgraph ETL["<b>ETL</b>"]
        E1["<b>Extraer</b>"] --> T1["<b>Transformar</b><br/>servidor intermedio"] --> L1["<b>Cargar</b><br/>solo lo limpio"]
    end
    subgraph ELT["<b>ELT</b>"]
        E2["<b>Extraer</b>"] --> L2["<b>Cargar en bruto</b><br/>esquema raw"] --> T2["<b>Transformar</b><br/>SQL en el almacén"]
    end
    class E1,E2 accion
    class T1,T2 proceso
    class L1 dato
    class L2 dato
    class ETL,ELT capa
    class L2,T2 foco
```

```nodos
ETL:
  concepto: etl
ELT:
  concepto: elt
E1:
  titulo: Extraer
  texto: Leer de la fuente (consulta a la base de la aplicación, una API, ficheros) sin modificar el dato.
E2:
  titulo: Extraer
  texto: Igual que en ETL. La diferencia está en lo que se hace después.
T1:
  titulo: Transformar fuera
  texto: Con un programa propio (Python, Spark, una herramienta ETL). El almacén nunca ve el dato en bruto.
L1:
  titulo: Cargar lo limpio
  texto: Si la transformación tenía un error, el dato original ya no está en el almacén para repetirla.
L2:
  titulo: Cargar en bruto
  texto: El dato llega tal cual a un esquema raw. Si una transformación estaba mal, se corrige el SQL y se vuelve a ejecutar sobre el mismo bruto.
T2:
  concepto: dbt
  seccion: 46-ingenieria-de-datos/04-transformar-con-dbt
```

La gran ventaja de ELT es que **el bruto se conserva**: si mañana se descubre un error en la transformación, se corrige y se recalcula. En el laboratorio, el esquema `raw` de DuckDB guarda los pedidos tal cual y dbt construye encima las tablas limpias (lección 4).

| Situación | Opción |
|---|---|
| Hay que anonimizar o filtrar datos personales antes de que entren al sistema analítico | ETL, o al menos una transformación previa a la carga |
| El sistema analítico es potente y se quiere poder recalcular | ELT |
| El volumen en bruto es enorme y solo interesa un resumen | Transformar (agregar) antes de cargar |

## Lotes o *streaming*

- **Por lotes** (*batch*): se procesa un bloque acotado de datos cada cierto tiempo, por ejemplo «los pedidos de ayer» cada noche. Es más sencillo de construir, de probar y de repetir.
- ***Streaming*:** cada evento se procesa al llegar, con segundos o milisegundos de retraso. Suele apoyarse en un registro de eventos como Kafka (ver el tema *Mensajería: colas y Kafka*).

La pregunta que decide es **cuánto retraso tolera quien usa el dato**. Un informe mensual de ventas no gana nada con datos al segundo; detectar un fraude con tarjeta, sí.

| Situación | Opción |
|---|---|
| Informes diarios, cuadros de mando que se miran por la mañana | Lotes |
| Alertas, detección de fraude, inventario en tiempo real | *Streaming* |
| Se necesita algo de frescura, pero no al segundo | Lotes frecuentes (cada 5 o 15 minutos), más baratos que un *streaming* |

Este tema trata sobre todo de lotes: las mismas ideas (idempotencia, particiones, pruebas) valen para *streaming*, que añade problemas propios como el orden de los eventos y los que llegan tarde.

## Almacén, lago y *lakehouse*

- **Almacén de datos** (*data warehouse*): una base analítica con esquema definido, tablas y SQL. Los datos entran ya estructurados. Ejemplos: Snowflake, BigQuery, Redshift, o DuckDB en pequeño.
- **Lago de datos** (*data lake*): un almacenamiento de ficheros barato (un sistema de ficheros, o almacenamiento de objetos) donde se guarda **todo** en bruto, estructurado o no, y el esquema se aplica al leer. Fowler recoge la crítica habitual: que acabe siendo un vertedero de datos de calidad muy variable, un «pantano de datos» (*data swamp*). Su respuesta es que el lago guarda solo bruto a propósito, y que entender esa calidad es responsabilidad de quien lo usa.
- ***Lakehouse*:** ficheros abiertos en el lago (normalmente Parquet) más una capa de **formato de tabla** (Delta Lake, Apache Iceberg, Apache Hudi) que añade transacciones, esquema y versiones, de modo que se consultan con SQL como si fueran tablas de un almacén.

| Situación | Opción |
|---|---|
| Datos tabulares, consultas SQL, un equipo de analistas | Almacén |
| Mucho volumen, formatos variados (logs, imágenes, JSON), uso por ML | Lago |
| Se quiere el coste y la apertura del lago con transacciones y SQL | *Lakehouse* |

## Puntos clave

- OLTP sirve a la aplicación con muchas operaciones pequeñas por clave; OLAP sirve al análisis recorriendo millones de filas y pocas columnas.
- Analizar sobre la base de la aplicación compite con ella y pierde la historia; se copia a un sistema analítico.
- ETL transforma antes de cargar; ELT carga en bruto y transforma dentro del almacén, lo que permite recalcular.
- Lotes o *streaming* se decide por el retraso que tolera quien usa el dato, no por moda.
- Un almacén guarda tablas con esquema; un lago guarda ficheros en bruto; un *lakehouse* añade a los ficheros del lago transacciones y esquema.
- El trabajo del ingeniero de datos no acaba al mover el dato: incluye que llegue a tiempo, completo y correcto.

## Referencias

- Wikipedia, [Online transaction processing](https://en.wikipedia.org/wiki/Online_transaction_processing) y [Online analytical processing](https://en.wikipedia.org/wiki/Online_analytical_processing).
- Wikipedia, [Extract, transform, load](https://en.wikipedia.org/wiki/Extract,_transform,_load) y [Extract, load, transform](https://en.wikipedia.org/wiki/Extract,_load,_transform).
- Martin Fowler, [Reporting Database](https://martinfowler.com/bliki/ReportingDatabase.html) y [Data Lake](https://martinfowler.com/bliki/DataLake.html).
- Wikipedia, [Data warehouse](https://en.wikipedia.org/wiki/Data_warehouse), [Data lake](https://en.wikipedia.org/wiki/Data_lake) y [Data lakehouse](https://en.wikipedia.org/wiki/Data_lakehouse).
- dbt, [ELT](https://docs.getdbt.com/terms/elt).
