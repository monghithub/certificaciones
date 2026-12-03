# Práctica: la familia de los animales

## Lo que vas a aprender

- **2.2.1** Crear clases hijas que heredan de `Animal` y llaman a `super`.
- **2.2.2** Sobrescribir `hablar` en cada hija y ampliar `presentarse` en el gato.
- **2.2.3** Preguntar por la familia y llegar hasta `Object` y `object`.

## Qué vas a hacer

Vas a ejecutar una familia de animales:

- 🍪 `Animal` es la madre: tiene nombre, sabe `hablar` («...») y sabe `presentarse`.
- 🍪 `Perro` y `Gato` son hijas 👪. Cada una habla a su manera, y el gato además ronronea al presentarse.
- 🧸 `burbuja` es un `Animal` sin más: usa lo de la madre.

Al final, el programa pregunta por la familia de Toby.

## El código

[//]: # (practica:22-animales)

```java pestaña
class Animal {
    String nombre;

    Animal(String nombre) {
        this.nombre = nombre;
    }

    String hablar() {
        return "...";
    }

    String presentarse() {
        return "Soy " + nombre + " y digo " + hablar();
    }
}

class Perro extends Animal {
    Perro(String nombre) {
        super(nombre);
    }

    @Override
    String hablar() {
        return "¡guau!";
    }
}

class Gato extends Animal {
    Gato(String nombre) {
        super(nombre);
    }

    @Override
    String hablar() {
        return "¡miau!";
    }

    @Override
    String presentarse() {
        return super.presentarse() + " y ronroneo";
    }
}

void main() {
    var toby = new Perro("Toby");
    var misi = new Gato("Misi");
    var burbuja = new Animal("Burbuja");
    IO.println(toby.presentarse());
    IO.println(misi.presentarse());
    IO.println(burbuja.presentarse());

    IO.println(toby instanceof Animal);
    IO.println(Perro.class.getSuperclass().getSimpleName());
    IO.println(Animal.class.getSuperclass().getSimpleName());
}
```

```python pestaña
class Animal:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    def hablar(self) -> str:
        return "..."

    def presentarse(self) -> str:
        return f"Soy {self.nombre} y digo {self.hablar()}"


class Perro(Animal):
    def __init__(self, nombre: str) -> None:
        super().__init__(nombre)

    def hablar(self) -> str:
        return "¡guau!"


class Gato(Animal):
    def __init__(self, nombre: str) -> None:
        super().__init__(nombre)

    def hablar(self) -> str:
        return "¡miau!"

    def presentarse(self) -> str:
        return super().presentarse() + " y ronroneo"


toby = Perro("Toby")
misi = Gato("Misi")
burbuja = Animal("Burbuja")
print(toby.presentarse())
print(misi.presentarse())
print(burbuja.presentarse())

print(isinstance(toby, Animal))
print(Perro.__base__.__name__)
print(Animal.__base__.__name__)
```

Salida:

```java pestaña
Soy Toby y digo ¡guau!
Soy Misi y digo ¡miau! y ronroneo
Soy Burbuja y digo ...
true
Animal
Object
```

```python pestaña
Soy Toby y digo ¡guau!
Soy Misi y digo ¡miau! y ronroneo
Soy Burbuja y digo ...
True
Animal
object
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Lo heredado:** `presentarse` solo está escrito en `Animal`, pero Toby y Misi lo usan.
2. **A su manera:** `presentarse` llama a `hablar()`, y cada animal usa **su** `hablar`. Toby dice «¡guau!» aunque `presentarse` esté escrito en la madre.
3. **Lo añadido:** el gato usa `super` para presentarse como un animal y añade « y ronroneo».
4. **La familia:** Toby es un `Animal`. La madre de `Perro` es `Animal` y la de `Animal`, `Object` u `object`.

## Retos

1. Crea una clase hija `Vaca` que diga «¡muu!».
2. Haz que el perro, al presentarse, añada « y muevo la cola». Pista: copia lo que hace el gato.
3. En Java, cambia `hablar` por `habla` en `Perro` y ejecútalo. ¿Qué dice `@Override`? Haz lo mismo en Python: ¿qué dice Toby ahora?
4. Crea una clase `Cachorro` hija de `Perro` que diga «¡guau, guau!». ¿Qué responde `isinstance` o `instanceof` si preguntas si un cachorro es un `Animal`?

### Preguntas para pensar

1. ¿Por qué Toby dice «¡guau!» si `presentarse` está escrito en `Animal`? *Porque `presentarse` llama a `hablar()`, y el objeto es un perro: se usa el `hablar` del perro.*
2. ¿Por qué no hace falta escribir `extends Object` en `Animal`? *Porque toda clase sin madre escrita es hija de `Object` (Java) u `object` (Python).*
