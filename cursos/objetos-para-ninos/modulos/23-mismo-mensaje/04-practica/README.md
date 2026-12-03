# Práctica: la orquesta

## Lo que vas a aprender

- **2.3.1** Enviar el mismo mensaje a varios objetos y que cada uno responda a su manera.
- **2.3.2** Distinguir la sobrescritura de los instrumentos de la sobrecarga.
- **2.3.3** Probar qué pasa al meter en la orquesta un objeto de otra familia.

## Qué vas a hacer

Vas a dirigir una orquesta:

- 🍪 `Instrumento` es la madre: sabe decir su `nombre()` y `tocar()`.
- 🍪 `Tambor`, `Flauta` y `Guitarra` son hijas 👪 y sobrescriben los dos métodos.
- 🔁 Un `for` recorre la orquesta y envía a cada instrumento los mismos mensajes ✉️.

## El código

[//]: # (practica:23-orquesta)

```java pestaña
class Instrumento {
    String nombre() {
        return "El instrumento";
    }

    String tocar() {
        return "...";
    }
}

class Tambor extends Instrumento {
    @Override
    String nombre() {
        return "El tambor";
    }

    @Override
    String tocar() {
        return "¡Pom, pom!";
    }
}

class Flauta extends Instrumento {
    @Override
    String nombre() {
        return "La flauta";
    }

    @Override
    String tocar() {
        return "¡Fiu, fiu!";
    }
}

class Guitarra extends Instrumento {
    @Override
    String nombre() {
        return "La guitarra";
    }

    @Override
    String tocar() {
        return "¡Tlan, tlan!";
    }
}

void main() {
    List<Instrumento> orquesta = List.of(new Tambor(), new Flauta(), new Guitarra());
    for (Instrumento instrumento : orquesta) {
        IO.println(instrumento.nombre() + " hace " + instrumento.tocar());
    }
}
```

```python pestaña
class Instrumento:
    def nombre(self) -> str:
        return "El instrumento"

    def tocar(self) -> str:
        return "..."


class Tambor(Instrumento):
    def nombre(self) -> str:
        return "El tambor"

    def tocar(self) -> str:
        return "¡Pom, pom!"


class Flauta(Instrumento):
    def nombre(self) -> str:
        return "La flauta"

    def tocar(self) -> str:
        return "¡Fiu, fiu!"


class Guitarra(Instrumento):
    def nombre(self) -> str:
        return "La guitarra"

    def tocar(self) -> str:
        return "¡Tlan, tlan!"


orquesta: list[Instrumento] = [Tambor(), Flauta(), Guitarra()]
for instrumento in orquesta:
    print(f"{instrumento.nombre()} hace {instrumento.tocar()}")
```

Salida (la misma en los dos lenguajes):

```text
El tambor hace ¡Pom, pom!
La flauta hace ¡Fiu, fiu!
La guitarra hace ¡Tlan, tlan!
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Un solo mensaje:** el bucle siempre escribe `instrumento.tocar()`, pero cada instrumento suena distinto.
2. **El bucle no sabe qué hay:** no pregunta «si es un tambor…». Cada objeto sabe lo suyo.
3. **Sobrescritura, no sobrecarga:** `tocar()` tiene el mismo nombre y los mismos ingredientes (ninguno) en la madre y en las hijas.

## Retos

1. Añade un `Piano` que haga «¡Plin, plin!». ¿Has tenido que cambiar el `for`?
2. En Python, crea una clase `Pato` **sin** madre, con `nombre()` y `tocar()`, y métela en la orquesta. ¿Funciona? Intenta lo mismo en Java: ¿qué dice?
3. En Python, mete en la orquesta un objeto sin `tocar()`, por ejemplo el número `7`. Lee el error.
4. En Java, añade a `Tambor` un método `tocar(int veces)` que repita el sonido. Llámalo con `new Tambor().tocar(3)`. ¿Es sobrecarga o sobrescritura?

### Preguntas para pensar

1. ¿Por qué no hace falta cambiar el bucle al añadir el piano? *Porque el bucle solo envía `tocar()` y cada instrumento sabe responder.*
2. ¿Por qué el pato entra en la orquesta de Python y no en la de Java? *Python solo comprueba que sepa `tocar()`; Java exige que sea de la familia `Instrumento`.*
