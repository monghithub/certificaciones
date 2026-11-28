# Tablas hash

## Objetivos de aprendizaje

- **3.1** Explicar cómo una tabla hash consigue búsquedas en O(1) de media.
- **3.2** Respetar el contrato de `equals` y `hashCode` en Java.
- **3.3** Evitar claves mutables.

## Cómo funcionan

`dict` y `set` en Python, `HashMap` y `HashSet` en Java son **tablas hash**:

1. Se calcula el **hash** de la clave: un número derivado de su contenido.
2. El hash indica una **posición** en un array interno.
3. Si dos claves caen en la misma posición (**colisión**), se guardan juntas y se distinguen comparándolas con `equals` (o `==` en Python).

```mermaid
flowchart LR
    K1["<b>clave «ana»</b>"]
    K2["<b>clave «luis»</b>"]
    K3["<b>clave «eva»</b>"]
    H["<b>hash(clave)</b><br/>módulo del tamaño"]
    subgraph ARR["<b>Array interno</b>"]
        C0["<b>posición 0</b><br/>luis"]
        C1["<b>posición 1</b><br/>vacía"]
        C2["<b>posición 2</b><br/>ana, eva"]
        C3["<b>posición 3</b><br/>vacía"]
    end
    K1 --> H
    K2 --> H
    K3 --> H
    H --> C0
    H --> C2
    class K1,K2,K3 dato
    class H proceso
    class C0,C1,C3 componente
    class C2 aviso
    class C2 foco
```

```nodos
K1:
  titulo: Clave
  texto: Cualquier valor cuyo hash dependa solo de su contenido. Las posiciones de este dibujo son un ejemplo.
K2:
  titulo: Clave
  texto: Su hash la lleva a una posición libre.
K3:
  titulo: Clave
  texto: Cae en la misma posición que «ana». Es una colisión.
H:
  titulo: Función hash
  texto: Convierte la clave en un número y este, en una posición del array. Buscar es calcularla e ir directo, O(1) de media.
ARR:
  concepto: tabla-hash
C0:
  titulo: Posición ocupada
  texto: Una sola clave.
C1:
  titulo: Posición vacía
  texto: Un buen hash reparte las claves para que haya pocas colisiones.
C2:
  titulo: Colisión
  texto: Dos claves en la misma posición se distinguen comparándolas con equals (o == en Python). Con muchas colisiones, la búsqueda empeora.
  seccion: 00-algoritmos-y-estructuras/03-tablas-hash#el-contrato-de-equals-y-hashcode
C3:
  titulo: Posición vacía
  texto: El array crece cuando se llena demasiado.
```

Buscar es calcular el hash e ir a su posición: **O(1) de media**, sin importar el tamaño (lección 1: 0,04 µs con un millón de elementos). En el peor caso, con muchas colisiones, empeora; por eso importa que el hash reparta bien.

## El contrato de equals y hashCode

Para que funcionen, **dos objetos iguales deben tener el mismo hash**. En Java, si una clase redefine `equals`, debe redefinir `hashCode` de forma coherente. Probado con Java 25:

```java
static class PuntoSinEquals { int x, y; ... }       // sin equals ni hashCode
record Punto(int x, int y) {}                        // el record los genera

a.add(new PuntoSinEquals(1, 2));
a.contains(new PuntoSinEquals(1, 2));   // false
b.add(new Punto(1, 2));
b.contains(new Punto(1, 2));            // true
```

Sin `equals` ni `hashCode`, dos puntos con las mismas coordenadas son objetos **distintos**: el conjunto no encuentra el segundo. Los records (y las dataclasses de Python con `frozen=True`) generan los dos métodos a partir de sus campos.

## Claves mutables

Si se modifica un campo que interviene en el hash **después** de guardar el objeto, queda en la posición equivocada:

```java
PuntoMutable p = new PuntoMutable(1, 2);
c.add(p);
p.x = 99;
// contains(p)=false, size=1, iterando la encuentra=true
```

El objeto **sigue dentro** (tamaño 1, se encuentra al recorrer), pero `contains` lo busca en la posición del hash nuevo y no lo encuentra. Ni se puede borrar con `remove`. Por eso las claves deben ser **inmutables**: `String`, `Integer`, records. Python lo impone: una `list` no es *hashable* y no puede ser clave de un `dict` (Python 3.14 responde `TypeError: cannot use 'list' as a dict key (unhashable type: 'list')`); una `tuple` sí.

## Cuándo usarlas

- **Pertenencia** (`¿está x?`): conjunto en lugar de lista.
- **Índice por clave** (`cliente por id`): diccionario o mapa.
- **Contar** (`collections.Counter`, `Map.merge`).
- **Eliminar duplicados** conservando el orden: `dict.fromkeys(lista)` en Python; `LinkedHashSet` en Java.

No conservan un **orden** por clave (ni rangos): para eso, árboles (lección siguiente). Los `dict` de Python y `LinkedHashMap` mantienen el orden de inserción, no el de las claves.

## Puntos clave

- Hash → posición: búsqueda, inserción y borrado en O(1) de media.
- Objetos iguales, mismo hash: sin `equals` y `hashCode`, `contains` devolvió `false`.
- Records y dataclasses congeladas cumplen el contrato solos.
- Una clave modificada tras guardarla queda perdida dentro de la tabla: usa claves inmutables.
- Para pertenencia, índices y conteos, tablas hash; para orden y rangos, árboles.

## Referencias

- Wikipedia, [Hash table](https://en.wikipedia.org/wiki/Hash_table).
- Java, [Object (equals y hashCode)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html).
- Java, [HashMap](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html).
- Python Wiki, [Time complexity](https://wiki.python.org/moin/TimeComplexity).
