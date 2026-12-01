# El problema y la idea

## Objetivos de aprendizaje

- **1.1** Explicar qué problema resuelve la arquitectura hexagonal.
- **1.2** Describir la idea de puertos y adaptadores con un ejemplo.
- **1.3** Distinguir actores primarios y secundarios, y puertos de entrada y de salida.
- **1.4** Explicar por qué se llama «hexagonal» y por qué el número seis no importa.

## El problema: la lógica de negocio se filtra hacia fuera

Alistair Cockburn publicó la arquitectura hexagonal en 2005, en su artículo *Hexagonal (Ports & Adapters) Architecture*. Parte de una observación: uno de los grandes males del software es que **la lógica de negocio se mezcla con el código de la interfaz de usuario** (y, añade, con el de la base de datos). Cuando ocurre, aparecen tres problemas:

1. **No se puede probar de forma automática**, porque parte de la lógica depende de detalles visuales que cambian a menudo.
2. **No se puede pasar de un uso humano a un proceso por lotes**, porque la lógica está atada a la pantalla.
3. **No se puede dejar que otro programa use la aplicación**, por el mismo motivo.

Un ejemplo típico: un controlador web que valida la petición, comprueba en SQL si la sala está libre, decide si cabe la gente y guarda la reserva. Todo junto. Para probar «no se puede reservar una sala ocupada» hay que levantar un servidor web y una base de datos.

## La idea: puertos y adaptadores

La intención del patrón, en palabras de Cockburn: permitir que una aplicación funcione **igual si la usan personas, otros programas, pruebas automáticas o scripts por lotes**, y que se pueda desarrollar y probar **aislada de los dispositivos y bases de datos** con los que funcionará en producción.

Para conseguirlo, la aplicación se rodea de dos tipos de piezas:

| Pieza | Qué es | Quién la escribe | Ejemplo |
|---|---|---|---|
| **Puerto** | Una conversación con un propósito: «reservar una sala», «guardar salas», «avisar al usuario». Es una interfaz en el idioma del negocio | La aplicación | `ReservarSala`, `Salas`, `Notificaciones` |
| **Adaptador** | La traducción entre ese puerto y una tecnología concreta | La infraestructura | Un controlador REST, un repositorio JPA, un cliente de correo |

Cuando llega un evento del exterior a un puerto, un adaptador específico de la tecnología lo convierte en una llamada que la aplicación entiende. Cuando la aplicación tiene que enviar algo fuera, lo envía por un puerto a un adaptador, que lo convierte en lo que necesita la tecnología receptora. La aplicación **no sabe qué hay al otro lado** de cada adaptador.

```mermaid
flowchart LR
    subgraph EXT1["<b>Fuera</b><br/>quien usa la aplicación"]
        WEB["<b>Navegador</b>"]
        TEST["<b>Prueba automática</b>"]
    end
    subgraph APP["<b>Aplicación</b>"]
        PE["<b>Puerto de entrada</b><br/>ReservarSala"]
        NUC["<b>Reglas de negocio</b>"]
        PS["<b>Puerto de salida</b><br/>Salas"]
    end
    subgraph EXT2["<b>Fuera</b><br/>lo que usa la aplicación"]
        BD["<b>PostgreSQL</b>"]
        MEM["<b>Memoria</b>"]
    end
    WEB -->|"adaptador REST"| PE
    TEST -->|"llamada directa"| PE
    PE --> NUC --> PS
    PS -->|"adaptador JPA"| BD
    PS -->|"adaptador en memoria"| MEM
    class WEB,TEST actor
    class PE,PS componente
    class NUC idea
    class BD,MEM dato
    class NUC foco
```

```nodos
EXT1:
  titulo: Actores primarios
  texto: Ponen en marcha a la aplicación. Entran por los puertos de entrada.
APP:
  concepto: arquitectura-hexagonal
WEB:
  titulo: Navegador
  texto: Un usuario que llega por HTTP. Un adaptador REST traduce su petición a una llamada al puerto.
TEST:
  titulo: Prueba automática
  texto: Usa el mismo puerto que el navegador, sin servidor web. Es la ventaja principal del patrón.
PE:
  concepto: puerto-de-entrada
NUC:
  concepto: dominio
PS:
  concepto: puerto-de-salida
EXT2:
  titulo: Actores secundarios
  texto: La aplicación los pone en marcha. Se alcanzan por los puertos de salida.
BD:
  titulo: PostgreSQL
  texto: Base de datos real, a la que se llega con un adaptador JPA.
MEM:
  titulo: Memoria
  texto: Implementación en memoria del mismo puerto, útil en pruebas y en desarrollo.
```

Fíjate en la simetría: el navegador y la prueba usan **el mismo puerto de entrada**; PostgreSQL y la memoria implementan **el mismo puerto de salida**. Cambiar uno por otro no toca las reglas de negocio.

## Actores primarios y secundarios

Cockburn toma estos términos de los casos de uso:

- Un **actor primario** pone en marcha a la aplicación para que haga una de sus funciones: un usuario, otro programa, una prueba. Usa los **puertos de entrada** (en inglés se les llama *driving ports*, «los que conducen»).
- Un **actor secundario** es al que la aplicación pone en marcha, para obtener una respuesta o solo para avisarle: una base de datos, un servicio de correo, otro microservicio. Se alcanza por los **puertos de salida** (*driven ports*, «los conducidos»).

La diferencia está en **quién empieza la conversación**, no en la dirección de los datos. Una consulta a la base de datos devuelve datos a la aplicación, pero es la aplicación quien la inicia: es un puerto de salida.

| Situación | ¿Quién inicia? | Tipo de puerto |
|---|---|---|
| Un usuario pide reservar una sala por la web | El usuario | Entrada |
| Llega un mensaje de una cola con un pedido nuevo | El sistema que publica en la cola | Entrada |
| La aplicación lee las reservas existentes de la base de datos | La aplicación | Salida |
| La aplicación envía un correo de confirmación | La aplicación | Salida |
| La aplicación consulta el tipo de cambio a una API externa | La aplicación | Salida |

## Por qué un hexágono

El hexágono **no es un hexágono porque el número seis importe**. Cockburn lo eligió por dos razones:

- Para **romper con el dibujo de capas apiladas**, que sugiere un arriba (la interfaz) y un abajo (la base de datos) distintos. En hexagonal, todo lo de fuera se trata de forma simétrica: dentro está la aplicación y fuera, todo lo demás.
- Para **dejar sitio en el dibujo** a los puertos y adaptadores que hagan falta. En su experiencia, una aplicación tiene pocos puertos: dos, tres o cuatro.

Por eso el nombre alternativo, y más descriptivo, es **puertos y adaptadores**.

## Puntos clave

- La arquitectura hexagonal (Cockburn, 2005) separa la aplicación de su entorno con puertos y adaptadores.
- Su objetivo es que la aplicación funcione igual con personas, programas, pruebas o scripts, y que se pueda probar sin su infraestructura real.
- Un puerto es una interfaz con un propósito, escrita por la aplicación en el idioma del negocio.
- Un adaptador traduce entre un puerto y una tecnología. Un puerto puede tener varios adaptadores.
- Los actores primarios inician la conversación (puertos de entrada); los secundarios la reciben (puertos de salida).
- Lo que distingue entrada de salida es quién inicia la conversación, no hacia dónde van los datos.
- El seis no importa: el hexágono solo sirve para dibujar un dentro y un fuera simétricos.

## Referencias

- Alistair Cockburn, [Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture/) (artículo original de 2005).
- Martin Fowler, [Presentation Domain Data Layering](https://martinfowler.com/bliki/PresentationDomainDataLayering.html), sobre las capas clásicas.

## Errores comunes

### «Hexagonal significa tener seis capas»

No. El número de lados es un recurso de dibujo para tener sitio donde poner puertos. Lo que importa es la separación entre dentro (la aplicación) y fuera (todo lo demás). Puede haber dos puertos o diez.

### «El puerto es el controlador REST»

El controlador es un **adaptador** de entrada: traduce HTTP. El puerto es la interfaz que el controlador llama (`ReservarSala`), y no sabe nada de HTTP. Si mañana la misma operación llega por una cola de mensajes, se escribe otro adaptador y el puerto no cambia.

### «Leer de la base de datos es un puerto de entrada, porque entran datos»

La dirección de los datos no decide el tipo de puerto. Lo decide quién inicia la conversación. La aplicación pide los datos, así que es un puerto de **salida**.

### «Hexagonal es lo mismo que separar en carpetas controller, service y repository»

Esa separación es la arquitectura en capas de siempre. La diferencia está en **quién define las interfaces**: en hexagonal, el puerto `Salas` lo define la aplicación con sus palabras, y la infraestructura lo implementa. En una arquitectura en capas típica, el servicio depende directamente del repositorio de la tecnología de persistencia.

### «Con hexagonal ya no hay base de datos que probar»

Las reglas de negocio se prueban sin base de datos, pero los adaptadores siguen necesitando sus propias pruebas de integración contra la tecnología real. Hexagonal no elimina esas pruebas: las separa.
