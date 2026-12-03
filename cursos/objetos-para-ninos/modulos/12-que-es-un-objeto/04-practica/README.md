# Práctica: dos mascotas virtuales

## Lo que vas a aprender

- **1.2.1** Ver cómo un objeto junta sus datos y sus acciones.
- **1.2.2** Reconocer lo que sabe, lo que hace y quién es cada mascota.
- **1.2.3** Enviar mensajes a un objeto.

## Qué vas a hacer

Vas a ejecutar un programa con dos mascotas virtuales, Luna y Coco. Cada una sabe su nombre y su hambre 🎒, y sabe comer, jugar y decir cómo está 🎮.

Todavía no hace falta que entiendas cada línea de `class Mascota`: la explica el módulo siguiente. Fíjate en los mensajes que reciben las mascotas y en cómo cambia su hambre.

## El código

[//]: # (practica:12-mascota)

```java pestaña
class Mascota {
    String nombre;
    int hambre = 5;

    Mascota(String nombre) {
        this.nombre = nombre;
    }

    void comer() {
        hambre = hambre - 3;
        if (hambre < 0) {
            hambre = 0;
        }
    }

    void jugar() {
        hambre = hambre + 2;
    }

    String comoEstas() {
        if (hambre > 4) {
            return nombre + " tiene mucha hambre (hambre " + hambre + ")";
        }
        return nombre + " está feliz (hambre " + hambre + ")";
    }
}

void main() {
    var luna = new Mascota("Luna");
    var coco = new Mascota("Coco");

    IO.println(luna.comoEstas());
    luna.comer();
    IO.println(luna.comoEstas());
    IO.println(coco.comoEstas());

    luna.jugar();
    luna.jugar();
    IO.println(luna.comoEstas());
}
```

```python pestaña
class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hambre = 5

    def comer(self):
        self.hambre = self.hambre - 3
        if self.hambre < 0:
            self.hambre = 0

    def jugar(self):
        self.hambre = self.hambre + 2

    def como_estas(self):
        if self.hambre > 4:
            return f"{self.nombre} tiene mucha hambre (hambre {self.hambre})"
        return f"{self.nombre} está feliz (hambre {self.hambre})"


luna = Mascota("Luna")
coco = Mascota("Coco")

print(luna.como_estas())
luna.comer()
print(luna.como_estas())
print(coco.como_estas())

luna.jugar()
luna.jugar()
print(luna.como_estas())
```

Salida (la misma en los dos lenguajes):

```text
Luna tiene mucha hambre (hambre 5)
Luna está feliz (hambre 2)
Coco tiene mucha hambre (hambre 5)
Luna tiene mucha hambre (hambre 6)
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Cada mascota es ella misma:** Luna come, pero Coco sigue con hambre 5. Cada una tiene su propia mochila 🎒.
2. **Mensajes, no cambios a mano:** el programa nunca escribe `hambre = …`. Envía `comer()` y `jugar()`, y la mascota cambia su hambre.
3. **La regla vive en la mascota:** «el hambre no baja de 0» está dentro de `comer`. Nadie más tiene que acordarse.

## Retos

1. Haz que Coco también coma y muestra cómo está.
2. Crea una tercera mascota con el nombre que quieras.
3. Haz que Luna coma tres veces seguidas. ¿Baja su hambre de 0? ¿Por qué no?
4. Añade una acción `dormir` que baje el hambre en 1. Pista: cópiala de `comer` y cambia el número.

### Preguntas para pensar

1. ¿Por qué Coco no cambia cuando Luna come? *Porque son dos objetos distintos, cada uno con su propia hambre.*
2. Si quisieras que jugar diera más hambre, ¿qué tendrías que cambiar? *Solo la acción `jugar` de la mascota. El resto del programa sigue enviando el mismo mensaje.*
