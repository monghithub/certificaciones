# El objeto cuida sus reglas

## Lo que vas a aprender

- **2.1.2** Hacer que el objeto cuide sus propias reglas.

## Reglas que siempre se cumplen

Todo objeto tiene reglas que no se pueden romper. Por ejemplo:

- Una hucha no puede tener monedas negativas.
- El hambre de una mascota va de 0 a 10.
- Un semáforo solo puede estar en verde, ámbar o rojo.

Los programadores llaman a estas reglas *invariantes*: cosas que tienen que ser verdad **todo el rato**, pase lo que pase.

## ¿Quién cuida la regla?

Si el atributo es secreto 🔒, solo los métodos del objeto pueden cambiarlo. Así que basta con que **cada método** cuide la regla. Nadie más puede romperla.

```java pestaña
class Mascota {
    private String nombre;
    private int hambre = 5;      // regla: siempre entre 0 y 10

    Mascota(String nombre) {
        this.nombre = nombre;
    }

    void comer(int raciones) {
        hambre = hambre - raciones * 3;
        if (hambre < 0) {
            hambre = 0;
        }
    }

    void jugar() {
        hambre = hambre + 4;
        if (hambre > 10) {
            hambre = 10;
        }
    }

    String comoEstas() {
        return nombre + ": hambre " + hambre;
    }
}

void main() {
    var luna = new Mascota("Luna");
    luna.comer(5);
    IO.println(luna.comoEstas());
    luna.jugar();
    luna.jugar();
    luna.jugar();
    IO.println(luna.comoEstas());
}
```

```python pestaña
class Mascota:
    def __init__(self, nombre: str) -> None:
        self._nombre = nombre
        self._hambre = 5         # regla: siempre entre 0 y 10

    def comer(self, raciones: int) -> None:
        self._hambre = self._hambre - raciones * 3
        if self._hambre < 0:
            self._hambre = 0

    def jugar(self) -> None:
        self._hambre = self._hambre + 4
        if self._hambre > 10:
            self._hambre = 10

    def como_estas(self) -> str:
        return f"{self._nombre}: hambre {self._hambre}"


luna = Mascota("Luna")
luna.comer(5)
print(luna.como_estas())
luna.jugar()
luna.jugar()
luna.jugar()
print(luna.como_estas())
```

```text
Luna: hambre 0
Luna: hambre 10
```

Luna come 5 raciones: 5 − 15 daría −10, pero el método lo deja en 0. Después juega tres veces: 0 + 12 daría 12, pero el método lo deja en 10. Pase lo que pase, la regla se cumple.

## Decir que no

A veces, en lugar de corregir el valor, el objeto **dice que no** y avisa. Es lo que hace la hucha cuando intentas sacar más monedas de las que hay: no saca nada y muestra un aviso. Lo verás en la práctica.

¿Corregir o decir que no? Depende de la regla:

| Situación | Qué hace el objeto | Ejemplo |
|---|---|---|
| Pasarse un poco no es grave | Corrige el valor | El hambre se queda en 10 |
| Hacerlo sería un error | Dice que no y avisa | No se sacan monedas que no hay |

## El constructor también cuida

La regla tiene que cumplirse **desde que el objeto nace**. Por eso el constructor también la cuida: la mascota nace con hambre 5, que está entre 0 y 10.

```mermaid
flowchart TB
    subgraph M["🧸 <b>Mascota</b>"]
        R["📏 <b>Regla</b><br/>hambre entre 0 y 10"]
        C["🛠️ <b>Constructor</b><br/>nace con 5"]
        A["🎮 <b>comer, jugar</b><br/>corrigen si se pasan"]
    end
    C -->|"cumple"| R
    A -->|"cumplen"| R
    class R aviso
    class C,A accion
```

```nodos
M:
  titulo: La mascota
  texto: Su hambre es secreta, así que solo su constructor y sus métodos pueden cambiarla.
R:
  titulo: La regla
  texto: Lo que tiene que ser verdad todo el rato. Los programadores la llaman invariante.
C:
  titulo: El constructor
  texto: Hace que la regla se cumpla desde que el objeto nace.
A:
  titulo: Los métodos
  texto: Cada uno deja la regla cumplida al terminar, corrigiendo el valor o diciendo que no.
```

## Para recordar

- Las reglas que tienen que cumplirse todo el rato se llaman *invariantes*.
- Si el atributo es secreto, solo los métodos del objeto pueden romper la regla.
- Cada método, y también el constructor, deja la regla cumplida.
- El objeto puede corregir el valor o decir que no y avisar.

## Para saber más

- dev.java, [Creating Classes](https://dev.java/learn/language/oop/classes-objects/creating-classes/) (en inglés).
- Documentación de Python, [Classes](https://docs.python.org/3/tutorial/classes.html) (en inglés).
