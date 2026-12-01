# Medir antes de optimizar

## Objetivos de aprendizaje

- **1.1** Describir la latencia con percentiles y explicar por qué la media engaña.
- **1.2** Encontrar con un perfilador dónde se va el tiempo de verdad.
- **1.3** Fijar un objetivo de rendimiento antes de optimizar.
- **1.4** Saber cuándo una caché es la respuesta y cuándo no.

Los resultados son de Python 3.12 en un equipo de sobremesa.

## La media engaña

Un origen que tarda casi siempre 20 ms y, de vez en cuando, 400 ms. Doscientas consultas:

```text
media 35.3 ms | p50 20.1 | p95 20.2 | p99 400.1 | máximo 400.1
```

La media, 35 ms, describe una consulta que **no ocurre nunca**: ninguna tardó 35 ms. Los **percentiles** cuentan lo que pasa de verdad:

| Medida | Qué dice | En la prueba |
|---|---|---|
| p50 (mediana) | La mitad de las peticiones tarda menos | 20,1 ms |
| p95 | El 5 % tarda más | 20,2 ms |
| p99 | El 1 % tarda más | 400,1 ms |

Un p99 de 400 ms con 1000 peticiones por segundo son **10 usuarios cada segundo** esperando casi medio segundo. Y si una página hace 30 llamadas independientes, la probabilidad de que al menos una caiga en ese 1 % es 1 − 0,99³⁰, un 26 %: una de cada cuatro páginas. El p99 de las piezas acaba siendo la experiencia habitual del usuario. Por eso el libro de SRE de Google recomienda vigilar la distribución, no la media.

## Perfilar

Antes de optimizar hay que saber **dónde** se va el tiempo. Un informe que carga 20 000 pedidos, los serializa a JSON y busca los clientes VIP con una búsqueda en una lista, la sospechosa de siempre:

```text
   ncalls  tottime  cumtime  function
        1    0.000    0.026  informe
        1    0.013    0.013  json.encoder.iterencode
        1    0.008    0.008  clientes_vip
        1    0.005    0.005  cargar_pedidos
```

El perfilador (`cProfile`) mostró que la mitad del tiempo era **serializar el JSON** (13 ms), no la búsqueda en la lista (8 ms). Optimizar lo que se sospecha, sin medir, habría mejorado lo de menos.

```mermaid
flowchart LR
    O["<b>Objetivo</b><br/>p99 menor que 200 ms"]
    M["<b>Medir</b><br/>percentiles reales"]
    P["<b>Perfilar</b><br/>dónde se va el tiempo"]
    C["<b>Cambiar una cosa</b>"]
    V["<b>Volver a medir</b>"]
    O --> M --> P --> C --> V
    V -.->|"no se cumple"| P
    class O idea
    class M,V accion
    class P proceso
    class C componente
    class P foco
```

```nodos
O:
  titulo: Objetivo
  texto: Sin un objetivo concreto, no se sabe cuándo parar. Suele expresarse como un SLO sobre un percentil.
M:
  concepto: percentil
P:
  concepto: perfilador
C:
  titulo: Cambiar una cosa
  texto: Un cambio cada vez, para saber cuál ha tenido efecto.
V:
  titulo: Volver a medir
  texto: Con la misma carga y en las mismas condiciones. Si no mejora, se deshace el cambio.
```

## Objetivos antes que optimizaciones

Optimizar sin objetivo no termina nunca. Se fija primero, como un **SLO** sobre un percentil (tema de observabilidad): «el p99 de `GET /productos/{id}` es menor que 200 ms en el 99,9 % de los minutos». Después se mide, se perfila, se cambia **una cosa** y se vuelve a medir.

## ¿Es una caché la respuesta?

Una caché ayuda cuando:

- el mismo dato se lee **muchas veces** más de las que cambia;
- obtenerlo es **caro** (una consulta lenta, una llamada a otro servicio);
- se tolera que esté **algo desactualizado** durante un tiempo.

No ayuda, o empeora, cuando:

- los datos cambian casi tanto como se leen, y la tasa de aciertos es baja;
- la lentitud está en el propio cálculo de cada petición, distinto cada vez;
- hace falta el valor exacto al instante, como el saldo antes de un cargo;
- el problema real es una consulta sin índice: arreglarla resuelve la causa, y una caché solo la tapa.

## Puntos clave

- La media de la latencia describe una petición que puede no existir; usa p50, p95 y p99.
- El p99 de las piezas acaba siendo la experiencia habitual cuando una página hace muchas llamadas.
- Perfila antes de optimizar: en la prueba, lo lento era el JSON, no la búsqueda sospechosa.
- Fija un objetivo sobre un percentil y cambia una cosa cada vez, midiendo antes y después.
- Una caché compensa con muchas lecturas, datos caros de obtener y algo de tolerancia a datos antiguos.

## Referencias

- Google, [Site Reliability Engineering: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) y [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/).
- Python, [The Python Profilers](https://docs.python.org/3/library/profile.html).
