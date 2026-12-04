# Entidades, valores y agregados

## Objetivos de aprendizaje

- **4.5.1** Diseñar entidades, objetos de valor y agregados.

## Las tres piezas

El diseño guiado por el dominio (DDD) da nombre a tres tipos de objeto del modelo. Los dos primeros ya los conoces del nivel Medio:

| Pieza | Qué es | En la práctica |
|---|---|---|
| **Objeto de valor** | Definido por sus valores, inmutable | `Dinero` |
| **Entidad** | Con identidad que se mantiene aunque cambien sus datos | `Pedido` (id `P-1`), `Linea` |
| **Agregado** | Grupo de entidades y valores que se trata como una unidad, con una **raíz** | El pedido con sus líneas |

## El agregado y su raíz

Algunas reglas abarcan **varios objetos** a la vez: «el total del pedido no supera 500 €», «un pedido confirmado no admite líneas», «no hay dos líneas del mismo artículo». Ninguna línea puede garantizarlas sola. El **agregado** agrupa esos objetos y nombra una **raíz** que es **la única puerta de entrada**:

- Desde fuera solo se tiene referencia a la raíz (`Pedido`), nunca a sus partes internas (`Linea`).
- Todo cambio pasa por la raíz, que comprueba las reglas del conjunto.
- El agregado se guarda y se carga entero, y es la unidad de consistencia: después de cada operación, sus invariantes se cumplen.

```mermaid
flowchart LR
    F["🧑‍💻 <b>Código de fuera</b>"] -->|"anadir, confirmar"| P["🧾 <b>Pedido</b><br/>raíz del agregado"]
    subgraph AG["📦 <b>Agregado Pedido</b>"]
        P --> L1["📄 <b>Linea</b><br/>taza x3"]
        P --> D["💶 <b>Dinero</b><br/>valor"]
    end
    F -.->|"prohibido"| L1
    class F accion
    class P proceso
    class L1 dato
    class D dato
```

```nodos
F:
  titulo: Código de fuera
  texto: Servicios, controladores u otros agregados. Solo conocen la raíz.
AG:
  concepto: agregado
P:
  concepto: entidad
  texto: La raíz. Comprueba el límite, el estado y las líneas repetidas antes de cada cambio.
L1:
  titulo: Línea
  texto: Entidad interna. Solo se crea y cambia a través del pedido, así que no puede romper sus reglas.
D:
  concepto: objeto-de-valor
  texto: Importes inmutables que el agregado usa para sus cálculos.
```

## Cómo se ve en el código

```java
void anadir(String articulo, int unidades, Dinero precio) {
    if (estado != Estado.ABIERTO) throw new IllegalStateException("el pedido " + id + " ya está confirmado");
    if (unidades <= 0) throw new IllegalArgumentException("unidades no válidas");
    if (total().mas(precio.por(unidades)).centimos() > LIMITE.centimos()) {
        throw new IllegalStateException("superaría el límite de " + LIMITE.centimos());
    }
    // si el artículo ya está, suma a su línea; si no, crea una nueva
}
```

Reglas para diseñarlos:

- **Pequeños:** solo lo que debe ser consistente a la vez. Un cliente no forma parte del agregado pedido; el pedido guarda su **identificador**.
- **Referencias entre agregados por id**, no por objeto.
- **Un agregado por operación:** si una operación cambia dos agregados, revisa los límites o coordínalos con eventos.

## Puntos clave

- Objeto de valor: definido por sus valores. Entidad: por su identidad. Agregado: grupo con una raíz.
- La raíz es la única puerta de entrada y protege los invariantes del conjunto.
- Desde fuera no se guardan referencias a las partes internas del agregado.
- Agregados pequeños, referenciados entre sí por id y modificados de uno en uno.

## Referencias

- En «Informática Básica»: [Agregados](/c/informatica-basica/modulo/13-domain-driven-design/03-agregados) y [Por qué DDD](/c/informatica-basica/modulo/13-domain-driven-design/01-por-que-ddd).
- dev.java, [Records](https://dev.java/learn/language/oop/records/).
