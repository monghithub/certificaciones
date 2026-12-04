# Asociación, agregación y composición

## Objetivos de aprendizaje

- **2.5.1** Distinguir asociación, agregación y composición.

## Objetos que se conocen

La herencia relaciona **clases** («es un»). Pero la mayoría de relaciones de un programa son entre **objetos**: uno guarda una referencia a otro y le envía mensajes («tiene un», «conoce a»). Hay tres grados:

| Relación | Idea | ¿Quién crea la parte? | ¿La parte vive sin el todo? | Ejemplo |
|---|---|---|---|---|
| **Asociación** | Un objeto conoce a otro | Otro sitio | Sí | Un pedido conoce a su cliente |
| **Agregación** | «Todo-parte» débil | Otro sitio | Sí; puede estar en varios todos | Un equipo y sus miembros |
| **Composición** | «Todo-parte» fuerte | El todo | No: nace y muere con el todo | Un pedido y sus líneas |

```java pestaña
class Pedido {
    private final Cliente cliente;                      // asociación: lo recibe hecho
    private final List<Linea> lineas = new ArrayList<>(); // composición: las crea él

    Pedido(Cliente cliente) {
        this.cliente = cliente;
    }

    void anadir(String articulo, int unidades, int precio) {
        lineas.add(new Linea(articulo, unidades, precio));
    }
}
```

```python pestaña
class Pedido:
    def __init__(self, cliente: Cliente) -> None:
        self._cliente = cliente          # asociación: lo recibe hecho
        self._lineas: list[Linea] = []   # composición: las crea él

    def anadir(self, articulo: str, unidades: int, precio: int) -> None:
        self._lineas.append(Linea(articulo, unidades, precio))
```

## Cómo se nota en el código

- **Composición:** el todo crea las partes (`new Linea(...)` dentro de `Pedido`) y no las entrega a nadie para que las cambie. Si el pedido desaparece, sus líneas también.
- **Agregación y asociación:** el objeto **recibe** la referencia ya creada (por el constructor o un método) y otros pueden tener la misma referencia. Ana puede tener varios pedidos.

En Java y en Python la diferencia no está en la sintaxis (todo son referencias), sino en **quién crea** el objeto y **quién más lo conoce**. La agregación y la asociación se distinguen poco en el código; la agregación solo añade el matiz de «todo-parte».

```mermaid
flowchart LR
    subgraph P["🧾 <b>Pedido</b>"]
        L1["📄 <b>Línea</b><br/>2 x Taza"]
        L2["📄 <b>Línea</b><br/>1 x Tetera"]
    end
    C["🧑 <b>Cliente Ana</b><br/>vive por su cuenta"]
    P -->|"conoce"| C
    P2["🧾 <b>Otro pedido</b>"] -->|"conoce"| C
    class L1,L2 dato
    class C dato
    class P2 proceso
```

```nodos
P:
  concepto: composicion
  texto: El pedido crea sus líneas y las posee. Sin pedido, las líneas no tienen sentido.
L1:
  titulo: Línea de pedido
  texto: Parte del pedido. Se crea dentro de él.
L2:
  titulo: Línea de pedido
  texto: Otra parte del mismo pedido.
C:
  concepto: asociacion
  texto: El cliente existe antes y después de cualquier pedido, y varios pedidos lo conocen.
P2:
  titulo: Otro pedido
  texto: Comparte la referencia al mismo cliente.
```

## Por qué importa la diferencia

- **Composición:** el todo puede garantizar invariantes sobre sus partes (el total del pedido siempre cuadra) porque nadie más las cambia.
- **Asociación:** el objeto conocido puede cambiar por otros caminos. Si el pedido necesita el nombre del cliente tal como era al comprar, debe copiarlo, no confiar en la referencia.

## Puntos clave

- La herencia relaciona clases («es un»); la asociación, agregación y composición relacionan objetos («tiene un», «conoce a»).
- Asociación: un objeto conoce a otro que vive por su cuenta.
- Agregación: todo-parte débil; las partes existen sin el todo y pueden compartirse.
- Composición: el todo crea y posee sus partes, que no tienen sentido sin él.
- En el código se nota en quién crea el objeto y quién más tiene su referencia.

## Referencias

- dev.java, [Creating Classes](https://dev.java/learn/language/oop/classes-objects/creating-classes/).
- Documentación de Python, [A Word About Names and Objects](https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects).
