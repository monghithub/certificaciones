# Decidir y repetir

## Lo que vas a aprender

- **1.1.3** Decidir y repetir (`if`, `for`, `while`).

## Decidir con «si…»

En una atracción del parque hay un cartel: «Si mides más de 1,20 m, puedes subir. Si no, espera al año que viene». Los programas también toman decisiones así. La palabra es `if`, que significa «si» en inglés, y `else` significa «si no».

```java pestaña
void main() {
    double altura = 1.38;
    if (altura > 1.20) {
        IO.println("¡Puedes subir!");
    } else {
        IO.println("Espera al año que viene");
    }
}
```

```python pestaña
altura = 1.38
if altura > 1.20:
    print("¡Puedes subir!")
else:
    print("Espera al año que viene")
```

```text
¡Puedes subir!
```

Para comparar se usan estos signos:

| Signo | Significa | Ejemplo que es verdad |
|---|---|---|
| `>` / `<` | mayor que / menor que | `5 > 3` |
| `>=` / `<=` | mayor o igual / menor o igual | `3 >= 3` |
| `==` | igual que (dos signos `=`) | `2 == 2` |
| `!=` | distinto de | `2 != 3` |

Recuerda: un solo `=` guarda algo en una caja. Para **preguntar** si dos cosas son iguales se usan dos: `==`.

## Las llaves y los espacios

Java marca qué órdenes van dentro del `if` con llaves `{ … }`. Python usa **espacios al principio de la línea**: las órdenes que van dentro se escriben un poco más a la derecha.

Si en Python olvidas esos espacios, se queja:

```text
IndentationError: expected an indented block after 'if' statement on line 2
```

*Indented* significa «con sangría», es decir, movido a la derecha.

## Repetir un número de veces: `for`

Para hacer algo tres veces no hace falta escribirlo tres veces. Se usa `for`, que significa «para»: «para cada vuelta del 1 al 3, haz esto».

```java pestaña
void main() {
    for (int vuelta = 1; vuelta <= 3; vuelta++) {
        IO.println("Vuelta " + vuelta);
    }
}
```

```python pestaña
for vuelta in range(1, 4):
    print("Vuelta " + str(vuelta))
```

```text
Vuelta 1
Vuelta 2
Vuelta 3
```

Cada lenguaje lo cuenta a su manera:

- **Java:** empieza en 1 (`vuelta = 1`), sigue mientras `vuelta <= 3` y suma uno en cada vuelta (`vuelta++`).
- **Python:** `range(1, 4)` da 1, 2 y 3. ¡Ojo! El 4 no entra: el último número se queda fuera.

## Repetir mientras algo sea verdad: `while`

A veces no sabes cuántas vueltas hacen falta. Por ejemplo, comer galletas **mientras** quede alguna en el plato. Para eso está `while`, que significa «mientras».

```java pestaña
void main() {
    int galletas = 3;
    while (galletas > 0) {
        IO.println("¡Ñam! Quedan " + galletas);
        galletas = galletas - 1;
    }
    IO.println("Plato vacío");
}
```

```python pestaña
galletas = 3
while galletas > 0:
    print("¡Ñam! Quedan " + str(galletas))
    galletas = galletas - 1
print("Plato vacío")
```

```text
¡Ñam! Quedan 3
¡Ñam! Quedan 2
¡Ñam! Quedan 1
Plato vacío
```

Cuidado: si se te olvida restar una galleta (`galletas = galletas - 1`), siempre quedarán 3 y el programa no parará nunca. Si te pasa, pulsa **Ctrl** y **C** a la vez en el terminal para pararlo.

```mermaid
flowchart TB
    P{"🤔 <b>¿Quedan galletas?</b>"} -->|"sí"| C["🍪 <b>Comer una</b><br/>y restar 1"]
    C -->|"vuelve a preguntar"| P
    P -->|"no"| F["🏁 <b>Plato vacío</b>"]
    class P decision
    class C accion
    class F proceso
```

```nodos
P:
  titulo: La pregunta del while
  texto: Antes de cada vuelta, el programa comprueba si galletas es mayor que 0.
C:
  titulo: Una vuelta
  texto: Muestra el mensaje y resta una galleta. Sin esa resta, la pregunta siempre diría que sí.
F:
  titulo: Fin de la repetición
  texto: Cuando la respuesta es no, el programa sigue con la orden que hay después del while.
```

## Para recordar

- `if` decide: si algo es verdad, hace una cosa; con `else`, si no, hace otra.
- Para preguntar si dos cosas son iguales se usa `==`, con dos signos.
- `for` repite un número de veces; `while` repite mientras algo sea verdad.
- En `range(1, 4)` de Python el 4 no entra.
- Un `while` que no cambia nada no termina nunca: **Ctrl+C** lo para.

## Para saber más

- dev.java, [Control Flow Statements](https://dev.java/learn/language/constructs/basics/controlling-flow/) (en inglés).
- Documentación de Python, [More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html) (en inglés).
