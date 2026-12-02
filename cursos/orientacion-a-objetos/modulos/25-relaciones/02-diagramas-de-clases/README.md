# Diagramas de clases UML

## Objetivos de aprendizaje

- **2.5.2** Leer y dibujar diagramas de clases UML sencillos.

## Para qué sirven

Un **diagrama de clases** de **UML** (*Unified Modeling Language*, el lenguaje de modelado que mantiene el OMG) dibuja las clases y sus relaciones. Sirve para pensar un diseño en una pizarra o explicarlo a otra persona antes de escribir código, o para entender código existente. No hace falta dominar toda la especificación: con lo de esta lección se leen la mayoría de diagramas.

## Una clase

Una caja con tres partes: nombre, atributos y operaciones.

```text
┌────────────────────────────────┐
│            Producto            │   nombre (en cursiva o con {abstract} si es abstracta)
├────────────────────────────────┤
│ - nombre: String               │   atributos: visibilidad nombre: tipo
│ - precio: int                  │
│ - stock: int                   │
├────────────────────────────────┤
│ + vender(unidades: int): bool  │   operaciones: visibilidad nombre(parámetros): retorno
│ + reponer(unidades: int)       │
└────────────────────────────────┘
```

| Símbolo | Visibilidad | En Java | En Python |
|---|---|---|---|
| `+` | Pública | `public` | `nombre` |
| `-` | Privada | `private` | `_nombre` (convención) |
| `#` | Protegida | `protected` | `_nombre` (convención) |
| `~` | De paquete | Sin modificador | — |

Los miembros de clase (estáticos) se subrayan. Una interfaz lleva el estereotipo `«interface»` encima del nombre.

## Las relaciones

| Relación | Línea | Extremo | Se lee | Ejemplo |
|---|---|---|---|---|
| Herencia (generalización) | Continua | Triángulo hueco en la superclase | «es un» | `Responsable` → `Empleado` |
| Realización | Discontinua | Triángulo hueco en la interfaz | «implementa» | `Correo` → `Canal` |
| Asociación | Continua | Flecha abierta (opcional) hacia quien se conoce | «conoce a» | `Pedido` → `Cliente` |
| Agregación | Continua | Rombo **hueco** en el todo | «agrupa» | `Equipo` ◇— miembro |
| Composición | Continua | Rombo **relleno** en el todo | «se compone de» | `Pedido` ◆— `Linea` |
| Dependencia | Discontinua | Flecha abierta | «usa» | Un método recibe un objeto como parámetro |

En los extremos de una asociación se indica la **multiplicidad**: `1`, `0..1`, `*` (cero o más) o `1..*` (al menos uno). Un pedido tiene `1..*` líneas y un cliente `*` pedidos.

## El ejemplo de la práctica

Este curso dibuja sus diagramas con un estilo único de cajas pulsables, así que aquí el diagrama de clases va en texto, con la notación de UML:

```text
            1          *                1        1..*
 Cliente  ◄──────────────  Pedido  ◆──────────────────  Linea
 - nombre                  + anadir(...)                 - articulo
                           + total(): int                + importe(): int

                 «interface»
                    Canal
                      △
                      ┆  (realización)
              CanalConRegistro {abstract}
                      △
              ┌───────┴───────┐  (herencia)
            Correo           Sms
```

Y la misma información, como mapa de relaciones del curso:

```mermaid
flowchart LR
    PE["🧾 <b>Pedido</b>"] -->|"conoce 1"| CL["🧑 <b>Cliente</b>"]
    PE -->|"se compone de 1..*"| LI["📄 <b>Linea</b>"]
    CR["🧩 <b>CanalConRegistro</b><br/>abstracta"] -.->|"implementa"| CA["📜 <b>Canal</b><br/>interfaz"]
    CO["📧 <b>Correo</b>"] -->|"es un"| CR
    class PE,CO proceso
    class CL,LI dato
    class CR,CA aviso
```

```nodos
PE:
  titulo: Pedido
  texto: Conoce a un cliente (asociación) y se compone de una o más líneas (composición).
  seccion: 25-relaciones/01-asociacion-agregacion-composicion
CL:
  concepto: asociacion
  texto: El cliente vive por su cuenta y puede tener muchos pedidos.
LI:
  concepto: composicion
  texto: Las líneas nacen y mueren con su pedido. En UML, rombo relleno del lado del pedido.
CR:
  concepto: clase-abstracta
  texto: En UML, nombre en cursiva o con {abstract}.
CA:
  concepto: interfaz
  texto: En UML, estereotipo «interface» y realización con línea discontinua y triángulo hueco.
CO:
  concepto: herencia
  texto: En UML, línea continua con triángulo hueco hacia la superclase.
```

## Cuánto detalle

- **Para pensar o explicar:** solo nombres de clase y relaciones. Los atributos y métodos sobran.
- **Para documentar una pieza concreta:** los miembros públicos que importen.
- **Nunca** todos los getters y setters: ocultan lo importante.

## Puntos clave

- Una clase en UML es una caja con nombre, atributos y operaciones; `+ - # ~` indican la visibilidad.
- Herencia: línea continua con triángulo hueco; realización de interfaz: discontinua con triángulo hueco.
- Agregación: rombo hueco en el todo; composición: rombo relleno en el todo.
- La multiplicidad (`1`, `0..1`, `*`, `1..*`) dice cuántos objetos participan.
- Dibuja solo el detalle que sirve al propósito del diagrama.

## Referencias

- OMG, [Unified Modeling Language (UML)](https://www.omg.org/spec/UML/) y [About UML 2.5.1](https://www.omg.org/spec/UML/2.5.1/About-UML).
