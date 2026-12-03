# Práctica: la heladería

## Lo que vas a aprender

- **1.3.1** Fabricar varios objetos con un mismo molde.
- **1.3.2** Escribir atributos y métodos.
- **1.3.3** Preparar cada objeto con su constructor.
- **1.3.4** Ver qué pasa con dos etiquetas para un objeto y con la etiqueta vacía.

## Qué vas a hacer

Vas a programar una heladería. El molde `Helado` 🍪 tiene:

- 🎒 dos atributos: el `sabor` y el número de `bolas`;
- 🛠️ un constructor que los recibe;
- 🎮 dos métodos: `ponerBola` y `describir`.

Después fabricarás dos helados, pegarás una segunda etiqueta a uno de ellos y usarás una etiqueta vacía.

## El código

[//]: # (practica:13-helados)

```java pestaña
class Helado {
    String sabor;
    int bolas;

    Helado(String sabor, int bolas) {
        this.sabor = sabor;
        this.bolas = bolas;
    }

    void ponerBola() {
        bolas = bolas + 1;
    }

    String describir() {
        return "Helado de " + sabor + " con " + bolas + " bolas";
    }
}

void main() {
    var deLia = new Helado("fresa", 1);
    var deTeo = new Helado("chocolate", 2);
    deLia.ponerBola();
    IO.println(deLia.describir());
    IO.println(deTeo.describir());

    var deSuHermana = deLia;   // otra etiqueta para el mismo helado
    deSuHermana.ponerBola();
    IO.println(deLia.describir());

    Helado postre = null;      // etiqueta vacía: no apunta a ningún helado
    if (postre == null) {
        IO.println("Todavía no hay postre");
    }
}
```

```python pestaña
class Helado:
    def __init__(self, sabor: str, bolas: int) -> None:
        self.sabor = sabor
        self.bolas = bolas

    def poner_bola(self) -> None:
        self.bolas = self.bolas + 1

    def describir(self) -> str:
        return f"Helado de {self.sabor} con {self.bolas} bolas"


de_lia = Helado("fresa", 1)
de_teo = Helado("chocolate", 2)
de_lia.poner_bola()
print(de_lia.describir())
print(de_teo.describir())

de_su_hermana = de_lia   # otra etiqueta para el mismo helado
de_su_hermana.poner_bola()
print(de_lia.describir())

postre: Helado | None = None   # etiqueta vacía: no apunta a ningún helado
if postre is None:
    print("Todavía no hay postre")
```

Salida (la misma en los dos lenguajes):

```text
Helado de fresa con 2 bolas
Helado de chocolate con 2 bolas
Helado de fresa con 3 bolas
Todavía no hay postre
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Un molde, dos helados:** el de Lía y el de Teo salen del mismo molde. Cada uno tiene su sabor y sus bolas.
2. **El constructor obliga:** no se puede fabricar un helado sin decir su sabor y sus bolas.
3. **Dos etiquetas, un helado:** la hermana le pone una bola a «su» helado. ¡Y el de Lía pasa a tener 3! Es el mismo helado.
4. **La etiqueta vacía:** `postre` no señala a ningún helado. Por eso se pregunta antes de pedirle nada.

## Retos

1. Fabrica un helado de limón con 3 bolas y muéstralo.
2. Haz que la hermana tenga **su propio** helado de fresa en lugar de compartir el de Lía. ¿Cuántas bolas tiene ahora el de Lía?
3. Añade un método `comerBola` (Java) o `comer_bola` (Python) que quite una bola, pero solo si queda alguna.
4. Quita el `if` y escribe `postre.describir()` directamente. Lee el error con calma: ¿qué te dice?

### Preguntas para pensar

1. ¿Por qué el helado de Lía tiene 3 bolas al final? *Porque `deSuHermana` y `deLia` son dos etiquetas del mismo helado: las dos bolas extra se pusieron al mismo objeto.*
2. ¿Qué ventaja tiene el constructor? *Que ningún helado nace sin sabor o sin bolas: hay que dárselos al fabricarlo.*
