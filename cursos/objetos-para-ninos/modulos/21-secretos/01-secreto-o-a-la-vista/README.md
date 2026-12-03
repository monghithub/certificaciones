# Secreto o a la vista

## Lo que vas a aprender

- **2.1.1** Marcar qué es secreto y qué está a la vista (`private`, `_`).

## Una hucha que cualquiera puede abrir

Imagina una hucha con la tapa abierta. Cualquiera puede meter la mano y poner o quitar monedas. ¡Incluso podría escribir en un papel «hay 1000 monedas» y meterlo dentro!

Hasta ahora, nuestros objetos eran así: desde fuera se podía escribir `hucha.monedas = 1000` y nadie lo impedía. Con eso, el objeto ya no puede cuidar sus reglas.

## Cerrar con llave 🔒

La solución es guardar lo que sabe el objeto **en secreto** 🔒. Desde fuera solo se usan sus botones 🎮, que están **a la vista** 🔓. Los programadores lo llaman *encapsular*: meter algo en una cápsula.

- **Java** tiene una palabra para el secreto: `private`, que significa «privado». Lo que no lleva `private` se puede usar desde fuera.
- **Python** no tiene esa palabra. Usa un acuerdo entre programadores: si el nombre empieza por guion bajo, como `_monedas`, significa «esto es interno, no lo toques desde fuera».

```java pestaña
// ---- Hucha.java ----
class Hucha {
    private int monedas = 0;     // 🔒 secreto

    void meter(int cantidad) {   // 🔓 a la vista
        monedas = monedas + cantidad;
    }

    int getMonedas() {           // 🔓 a la vista
        return monedas;
    }
}

// ---- Main.java ----
void main() {
    var hucha = new Hucha();
    hucha.meter(5);
    IO.println(hucha.getMonedas());
}
```

```python pestaña
class Hucha:
    def __init__(self) -> None:
        self._monedas = 0        # 🔒 secreto (por acuerdo)

    def meter(self, cantidad: int) -> None:   # 🔓 a la vista
        self._monedas = self._monedas + cantidad

    def monedas(self) -> int:                 # 🔓 a la vista
        return self._monedas


hucha = Hucha()
hucha.meter(5)
print(hucha.monedas())
```

```text
5
```

## ¿Qué pasa si intentas abrirla?

Si desde `main` intentas escribir `hucha.monedas = 1000`, Java no te deja ni empezar:

```text
Main.java:3: error: monedas has private access in Hucha
    hucha.monedas = 1000;
         ^
```

*Has private access* significa «es privado». Solo el propio molde `Hucha` puede tocarlo.

Python, en cambio, **sí te deja** escribir `hucha._monedas = 1000`. El guion bajo es un aviso, no una cerradura. Por eso los programadores de Python respetan el acuerdo: si algo empieza por `_`, no se toca desde fuera.

```mermaid
flowchart LR
    F["🧒 <b>Desde fuera</b>"] -->|"✉️ pide meter(5)"| B["🔓 <b>meter, getMonedas</b><br/>botones a la vista"]
    B -->|"cambia"| S["🔒 <b>monedas</b><br/>secreto"]
    F -.->|"no puede tocar"| S
    class F proceso
    class B accion
    class S dato
```

```nodos
F:
  titulo: Desde fuera
  texto: Cualquier parte del programa que no sea el molde Hucha, por ejemplo main.
B:
  titulo: Botones a la vista
  texto: Los métodos sin private. Desde fuera se pueden usar para pedirle cosas a la hucha.
S:
  titulo: El secreto
  texto: El atributo private (Java) o con guion bajo (Python). Solo los métodos de la hucha lo cambian.
```

## ¿Por qué hay dos ficheros en Java?

Fíjate en que el ejemplo de Java tiene dos ficheros: `Hucha.java` con el molde y `Main.java` con `main`. Guárdalos en la misma carpeta y ejecuta `java Main.java`: Java encuentra los dos.

Hay un motivo. Si lo pones todo en un solo fichero, Java lo trata como un único programa. Entonces deja que `main` toque lo privado. Para que Java vigile el secreto, el molde tiene que ir en su propio fichero. Así se hace en los programas de verdad.

## Una buena costumbre

Empieza con **todos los atributos en secreto**. Solo pon a la vista los botones que de verdad hacen falta. Abrir algo más adelante es fácil; cerrarlo cuando otros ya lo usan rompe sus programas.

## Para recordar

- Encapsular es guardar en secreto 🔒 lo que sabe el objeto y dejar a la vista 🔓 solo sus botones.
- En Java, `private` hace que solo el propio molde pueda tocar algo.
- En Python, el guion bajo (`_monedas`) es un aviso que todos respetan, pero el lenguaje no lo impide.
- En Java, para que `private` funcione, el molde va en su propio fichero.
- Empieza con los atributos en secreto.

## Para saber más

- dev.java, [Creating Classes](https://dev.java/learn/language/oop/classes-objects/creating-classes/) (en inglés; apartado *Controlling Who Has Access to a Member*).
- Documentación de Python, [Private Variables](https://docs.python.org/3/tutorial/classes.html#private-variables) (en inglés).
