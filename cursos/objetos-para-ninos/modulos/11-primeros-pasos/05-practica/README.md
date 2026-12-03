# Práctica: la misión del cohete

## Lo que vas a aprender

- **1.1.1** Ejecutar un programa que muestra mensajes.
- **1.1.2** Usar una variable que cambia.
- **1.1.3** Decidir con `if` y repetir con `for` y `while`.
- **1.1.4** Llamar a una función con un parámetro.

## Qué vas a hacer

Vas a ejecutar el programa de una misión espacial. Usa todo lo que has aprendido en este módulo:

1. Una **función** `saludar` que da la bienvenida a quien pilota.
2. Una **variable** `cuenta` para la cuenta atrás, con un **`while`**.
3. Un **`for`** que visita tres planetas, y un **`if`** que avisa cuando hay agua.

## El código

Guarda el código de Java en un fichero `Main.java` o el de Python en `main.py`.

[//]: # (practica:11-cohete)

```java pestaña
void saludar(String nombre) {
    IO.println("¡Hola, " + nombre + "! Despegamos.");
}

void main() {
    saludar("Lía");

    int cuenta = 3;
    while (cuenta > 0) {
        IO.println("Cuenta atrás: " + cuenta);
        cuenta = cuenta - 1;
    }

    for (int planeta = 1; planeta <= 3; planeta++) {
        if (planeta == 2) {
            IO.println("Planeta " + planeta + ": ¡aquí hay agua!");
        } else {
            IO.println("Planeta " + planeta + ": solo rocas");
        }
    }
    IO.println("¡Misión cumplida!");
}
```

```python pestaña
def saludar(nombre):
    print("¡Hola, " + nombre + "! Despegamos.")


saludar("Lía")

cuenta = 3
while cuenta > 0:
    print("Cuenta atrás: " + str(cuenta))
    cuenta = cuenta - 1

for planeta in range(1, 4):
    if planeta == 2:
        print("Planeta " + str(planeta) + ": ¡aquí hay agua!")
    else:
        print("Planeta " + str(planeta) + ": solo rocas")
print("¡Misión cumplida!")
```

Salida (la misma en los dos lenguajes):

```text
¡Hola, Lía! Despegamos.
Cuenta atrás: 3
Cuenta atrás: 2
Cuenta atrás: 1
Planeta 1: solo rocas
Planeta 2: ¡aquí hay agua!
Planeta 3: solo rocas
¡Misión cumplida!
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

Si tienes Docker, también puedes usar las mismas versiones que el curso:

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **El orden:** primero el saludo, luego la cuenta atrás y luego los planetas. El ordenador hace las órdenes de arriba abajo.
2. **La variable que cambia:** `cuenta` empieza en 3 y baja de uno en uno hasta que el `while` para.
3. **La decisión:** solo el planeta 2 tiene agua, porque es el único que cumple `planeta == 2`.

## Retos

1. Cambia `"Lía"` por tu nombre.
2. Haz que la cuenta atrás empiece en 10.
3. Visita cinco planetas en lugar de tres. Pista: en Java cambia el `3` del `for`; en Python, el `4` de `range`.
4. Haz que el planeta 4 tenga hielo. Pista: añade otro caso con `else if` en Java o `elif` en Python.
5. Escribe una función `despedir` que muestre «¡Hasta la próxima, Lía!» y llámala al final.

### Preguntas para pensar

1. ¿Qué pasaría si quitas la línea `cuenta = cuenta - 1`? *El `while` no pararía nunca, porque `cuenta` siempre valdría 3. Tendrías que pararlo con Ctrl+C.*
2. ¿Por qué en Python hace falta `str(planeta)` y en Java no? *Java convierte solo el número en texto al pegarlo con `+`. Python necesita que se lo pidas.*
