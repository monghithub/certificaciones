# Accesores y propiedades

## Objetivos de aprendizaje

- **2.1.3** Usar accesores y propiedades con criterio.

## Getters y setters

Un **getter** devuelve un atributo (`getPrecio()`) y un **setter** lo cambia (`setPrecio(int)`). En Java son la forma habitual de dar acceso controlado a un atributo `private`:

```java pestaña
private int precio;

int getPrecio() {
    return precio;
}

void setPrecio(int precio) {
    if (precio < 0) {
        throw new IllegalArgumentException("precio negativo: " + precio);
    }
    this.precio = precio;
}
```

```python pestaña
@property
def precio(self) -> int:
    return self._precio

@precio.setter
def precio(self, precio: int) -> None:
    if precio < 0:
        raise ValueError(f"precio negativo: {precio}")
    self._precio = precio

# Se usa como un atributo: taza.precio = 500 ejecuta el setter
```

En Python, una **propiedad** (`@property`) hace lo mismo sin cambiar la sintaxis: quien escribe `taza.precio = 500` está llamando al setter. Por eso en Python se empieza con atributos normales y se convierten en propiedades cuando aparece una regla, sin tocar el código que los usa.

## Getters y setters de todo: un antipatrón

Generar un getter y un setter para cada atributo **no es encapsular**: cualquiera puede seguir poniendo cualquier valor, solo que con más ceremonia.

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿Alguien de fuera necesita leer el dato? | Getter (o propiedad de solo lectura) |
| ¿Puede cambiar libremente? | Setter que **valide** |
| ¿Cambia por una acción del negocio? | Un método con nombre de verbo: `vender`, `reponer`, `retirar` |
| ¿No debe cambiar nunca? | Sin setter; en Java, `final` |

El stock de la práctica no tiene setter: solo cambia al `vender` o `reponer`, que son las acciones del negocio y comprueban sus reglas.

```mermaid
flowchart TB
    Q{"❓ <b>¿Cómo cambia el dato?</b>"}
    Q -->|"nunca"| F["🔒 <b>Sin setter</b><br/>final en Java"]
    Q -->|"libremente, con reglas"| S["✏️ <b>Setter o propiedad</b><br/>que valide"]
    Q -->|"por una acción"| V["⚙️ <b>Método con verbo</b><br/>vender, reponer"]
    class Q decision
    class F aviso
    class S,V accion
```

```nodos
Q:
  titulo: Cómo cambia el dato
  texto: La forma de dar acceso depende de cómo cambia el dato en el negocio, no de que exista un atributo.
F:
  titulo: Dato que no cambia
  texto: Se asigna en el constructor. En Java, final impide reasignarlo.
S:
  concepto: propiedad-python
  texto: En Java, un setter que valida; en Python, una propiedad con setter. Se usa cuando el dato puede cambiar libremente dentro de unas reglas.
V:
  concepto: encapsulacion
  texto: Si el dato cambia por una acción del negocio, se ofrece esa acción y no un setter.
```

## Puntos clave

- Getters y setters dan acceso controlado a atributos privados; el setter debe validar.
- En Python, `@property` añade control sin cambiar la sintaxis de quien usa el atributo.
- Un getter y un setter para cada atributo no encapsula nada.
- Si un dato cambia por una acción del negocio, ofrece la acción (`vender`), no un setter.
- Lo que no debe cambiar no tiene setter; en Java se marca `final`.

## Referencias

- Documentación de Python, [`property`](https://docs.python.org/3/builtins/functions.html#property).
- Oracle, [Controlling Access to Members of a Class](https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html).
