# Práctica: el álbum de cromos

## Lo que vas a aprender

- **2.6.1** Comparar cromos que son iguales sin ser el mismo.
- **2.6.2** Hacer que el álbum se presente con un texto útil.
- **2.6.3** Contar los álbumes con un atributo del molde.

## Qué vas a hacer

Vas a programar un álbum de cromos de dinosaurios:

- 🍪 `Cromo` es un molde de datos (`record` o `@dataclass`): dos cromos con el mismo dinosaurio y número son iguales.
- 🍪 `Album` tiene una lista de cromos. Al pegar uno, comprueba si ya tiene **uno igual**: si es así, es un «¡Repe!».
- 🍪 `Album` se presenta con `toString` o `__str__` y cuenta cuántos álbumes se han creado.

## El código

[//]: # (practica:26-cromos)

```java pestaña
record Cromo(String dinosaurio, int numero) {
}

class Album {
    static int albumesCreados = 0;

    String duena;
    List<Cromo> cromos = new ArrayList<>();

    Album(String duena) {
        this.duena = duena;
        albumesCreados = albumesCreados + 1;
    }

    void pegar(Cromo cromo) {
        if (cromos.contains(cromo)) {
            IO.println("¡Repe! " + cromo);
        } else {
            cromos.add(cromo);
        }
    }

    @Override
    public String toString() {
        return "Álbum de " + duena + " con " + cromos.size() + " cromos";
    }
}

void main() {
    var cromo1 = new Cromo("Triceratops", 7);
    var cromo2 = new Cromo("Triceratops", 7);
    IO.println(cromo1 == cromo2);
    IO.println(cromo1.equals(cromo2));

    var deLia = new Album("Lía");
    var deTeo = new Album("Teo");
    deLia.pegar(cromo1);
    deLia.pegar(new Cromo("Diplodocus", 12));
    deLia.pegar(cromo2);
    deTeo.pegar(new Cromo("Estegosaurio", 3));

    IO.println(deLia);
    IO.println(deTeo);
    IO.println("Álbumes creados: " + Album.albumesCreados);
}
```

```python pestaña
from dataclasses import dataclass


@dataclass
class Cromo:
    dinosaurio: str
    numero: int


class Album:
    albumes_creados = 0

    def __init__(self, duena: str) -> None:
        self.duena = duena
        self.cromos: list[Cromo] = []
        Album.albumes_creados = Album.albumes_creados + 1

    def pegar(self, cromo: Cromo) -> None:
        if cromo in self.cromos:
            print(f"¡Repe! {cromo}")
        else:
            self.cromos.append(cromo)

    def __str__(self) -> str:
        return f"Álbum de {self.duena} con {len(self.cromos)} cromos"


cromo1 = Cromo("Triceratops", 7)
cromo2 = Cromo("Triceratops", 7)
print(cromo1 is cromo2)
print(cromo1 == cromo2)

de_lia = Album("Lía")
de_teo = Album("Teo")
de_lia.pegar(cromo1)
de_lia.pegar(Cromo("Diplodocus", 12))
de_lia.pegar(cromo2)
de_teo.pegar(Cromo("Estegosaurio", 3))

print(de_lia)
print(de_teo)
print(f"Álbumes creados: {Album.albumes_creados}")
```

Salida:

```java pestaña
false
true
¡Repe! Cromo[dinosaurio=Triceratops, numero=7]
Álbum de Lía con 2 cromos
Álbum de Teo con 1 cromos
Álbumes creados: 2
```

```python pestaña
False
True
¡Repe! Cromo(dinosaurio='Triceratops', numero=7)
Álbum de Lía con 2 cromos
Álbum de Teo con 1 cromos
Álbumes creados: 2
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Iguales, pero no el mismo:** según las dos primeras líneas, `cromo1` y `cromo2` no son el mismo objeto. Pero sí son iguales.
2. **El «¡Repe!»:** `contains` (Java) e `in` (Python) buscan un cromo **igual** en la lista. Por eso `cromo2` cuenta como repetido aunque sea otro objeto.
3. **Presentarse:** `IO.println(deLia)` y `print(de_lia)` usan el `toString` o el `__str__` del álbum. El cromo repetido se presenta solo, porque es un `record` o un `@dataclass`.
4. **Lo compartido:** la cuenta de álbumes está en el molde. Hay dos álbumes y la cuenta vale 2.

## Retos

1. Crea un tercer álbum para ti. ¿Cuánto vale ahora la cuenta?
2. Pega en el álbum de Teo un Triceratops número 7. ¿Es repe para Teo? ¿Por qué no?
3. Quita `record` y escribe `Cromo` como un molde normal (o quita `@dataclass` en Python). ¿Sigue saliendo el «¡Repe!»?
4. Haz que el álbum diga también cuántos cromos le faltan para tener 20.

### Preguntas para pensar

1. ¿Por qué `cromo2` es repe si es otro objeto? *Porque el álbum busca un cromo **igual**, no **el mismo**, y `record` y `@dataclass` comparan por los datos.*
2. ¿Por qué la cuenta de álbumes no está en cada álbum? *Porque es de todos: cada álbum solo sabe lo suyo, y la cuenta la lleva el molde.*
