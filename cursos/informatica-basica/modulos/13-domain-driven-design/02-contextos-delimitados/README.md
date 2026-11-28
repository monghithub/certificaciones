# Contextos delimitados

## Objetivos de aprendizaje

- **2.1** Explicar qué es un contexto delimitado y por qué un modelo único no funciona.
- **2.2** Encontrar los límites entre contextos.
- **2.3** Dibujar un mapa de contextos con sus relaciones.

## Un modelo para todo no funciona

Intentar un único modelo de «Producto» para toda la empresa acaba en una clase enorme que nadie entiende:

| Contexto | Qué es un producto para él |
|---|---|
| **Catálogo** | Nombre, descripción, fotos, categorías, atributos para buscar |
| **Almacén** | Ubicación, peso, dimensiones, existencias por almacén |
| **Facturación** | Precio, tipo de IVA, código contable |
| **Envíos** | Bultos, si es frágil o peligroso |

Cada uno necesita datos y reglas distintos, y cambia por motivos distintos. Un **contexto delimitado** es el límite dentro del cual un modelo y su lenguaje son **coherentes**. Dentro, «producto» significa una sola cosa; fuera, puede significar otra. Los contextos comparten un **identificador** (el código del producto), no el modelo.

## Encontrar los límites

Pistas de que hay un límite:

- La misma palabra significa cosas distintas para grupos distintos («cliente» para comercial y para facturación).
- Equipos u organizaciones distintos, con ritmos de cambio distintos.
- Procesos de negocio que pueden funcionar con cierta independencia.
- Datos que unos crean y otros solo consultan.

Un contexto delimitado suele corresponder a **un equipo** y a una unidad desplegable (un módulo de un monolito modular o un servicio). No es lo mismo que un subdominio: el subdominio está en el **problema** (el negocio); el contexto, en la **solución** (el software). Lo ideal es que coincidan, pero no siempre pasa, sobre todo con sistemas heredados.

## Mapa de contextos

Un **mapa de contextos** muestra los contextos y cómo se relacionan. Las relaciones de DDD:

| Relación | Qué significa |
|---|---|
| **Socios** (*partnership*) | Dos equipos coordinan su evolución y fallan o aciertan juntos |
| **Núcleo compartido** (*shared kernel*) | Comparten una pequeña parte del modelo, que solo cambian de acuerdo |
| **Cliente-proveedor** | El de arriba (proveedor) tiene en cuenta las necesidades del de abajo |
| **Conformista** | El de abajo adopta el modelo del de arriba tal cual, sin poder influir |
| **Capa anticorrupción** | El de abajo traduce el modelo ajeno al suyo para protegerse (lección 5) |
| **Servicio de host abierto** y **lenguaje publicado** | El de arriba ofrece una API estable y documentada para todos |
| **Caminos separados** | No se integran: cada uno resuelve lo suyo |

Por ejemplo: Pedidos es **cliente** de Catálogo; Pedidos se integra con el proveedor de pagos externo mediante una **capa anticorrupción**; Facturación es **conformista** con el formato de la Agencia Tributaria.

```mermaid
flowchart LR
    CAT["<b>Catálogo</b><br/>proveedor"]
    PED["<b>Pedidos</b>"]
    PAG["<b>Pasarela de pagos</b><br/>sistema externo"]
    ACL["<b>Capa anticorrupción</b>"]
    FAC["<b>Facturación</b>"]
    AEAT["<b>Agencia Tributaria</b><br/>formato oficial"]
    CAT -->|"cliente-proveedor"| PED
    PAG --> ACL -->|"traduce a su modelo"| PED
    AEAT -->|"conformista"| FAC
    class CAT,PED,FAC componente
    class PAG,AEAT servicio
    class ACL proceso
    class PED foco
```

```nodos
CAT:
  titulo: Catálogo
  texto: Contexto de arriba (upstream). Como proveedor, tiene en cuenta lo que necesita Pedidos.
PED:
  concepto: contexto-delimitado
PAG:
  titulo: Pasarela de pagos
  texto: Modelo ajeno que Pedidos no controla.
ACL:
  concepto: capa-anticorrupcion
FAC:
  titulo: Facturación
  texto: Adopta tal cual el modelo de la Agencia Tributaria, porque no puede influir en él.
AEAT:
  titulo: Agencia Tributaria
  texto: "Define el formato y no negocia: el contexto de abajo se conforma."
```

## Puntos clave

- Un modelo único para toda la empresa se vuelve inmanejable.
- Un contexto delimitado es el límite de coherencia de un modelo y su lenguaje; entre contextos se comparten identificadores.
- Los límites se ven en palabras con significados distintos, equipos distintos y procesos independientes.
- El mapa de contextos documenta relaciones como cliente-proveedor, conformista o capa anticorrupción.

## Referencias

- Martin Fowler, [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html).
- DDD Crew, [Context Mapping](https://github.com/ddd-crew/context-mapping).
- DDD Crew, [Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas).
- Eric Evans, [DDD Reference](https://www.domainlanguage.com/ddd/reference/).
