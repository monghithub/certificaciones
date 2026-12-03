# Conoce a, tiene, está hecho de

## Lo que vas a aprender

- **2.5.1** Distinguir «conoce a», «tiene» y «está hecho de».

## Objetos que se relacionan

En la herencia, una clase **es un** tipo de otra: un perro es un animal. Pero muchas veces dos objetos se relacionan de otra forma. Piensa en una bicicleta:

- La bici **está hecha de** ruedas 🧱. Las ruedas son parte de la bici.
- Un garaje **tiene** bicis. Las bicis entran y salen, pero existen fuera del garaje.
- Lía **conoce a** su bici 🤝. Sabe cuál es y puede usarla, pero la bici no es una parte de Lía.

Las tres relaciones se escriben igual en código: un atributo que señala a otro objeto. Lo que cambia es **quién crea** el objeto y **qué pasa** si el otro desaparece.

| Relación | Ejemplo | Cómo se reconoce |
|---|---|---|
| 🧱 Está hecho de | La bici y sus ruedas | El objeto crea sus partes; sin él, no tienen sentido |
| Tiene | El garaje y sus bicis | Guarda objetos que vienen de fuera y pueden irse |
| 🤝 Conoce a | Lía y su bici | Solo sabe dónde está el otro; cada uno vive por su cuenta |

Los programadores las llaman *composición*, *agregación* y *asociación*.

## En código

```java pestaña
class Rueda {
    int pulgadas = 20;
}

class Bici {
    String color;
    Rueda delantera = new Rueda();   // 🧱 la bici crea sus ruedas
    Rueda trasera = new Rueda();

    Bici(String color) {
        this.color = color;
    }
}

class Ciclista {
    String nombre;
    Bici bici;                        // 🤝 conoce a su bici

    Ciclista(String nombre, Bici bici) {
        this.nombre = nombre;
        this.bici = bici;
    }
}

class Garaje {
    List<Bici> bicis = new ArrayList<>();   // tiene bicis

    void guardar(Bici bici) {
        bicis.add(bici);
    }
}

void main() {
    var roja = new Bici("roja");
    var lia = new Ciclista("Lía", roja);
    var teo = new Ciclista("Teo", roja);
    var garaje = new Garaje();
    garaje.guardar(roja);
    IO.println(lia.nombre + " y " + teo.nombre + " conocen la bici " + roja.color);
    IO.println("Rueda delantera: " + roja.delantera.pulgadas + " pulgadas");
    IO.println("Bicis en el garaje: " + garaje.bicis.size());
}
```

```python pestaña
class Rueda:
    def __init__(self) -> None:
        self.pulgadas = 20


class Bici:
    def __init__(self, color: str) -> None:
        self.color = color
        self.delantera = Rueda()    # 🧱 la bici crea sus ruedas
        self.trasera = Rueda()


class Ciclista:
    def __init__(self, nombre: str, bici: Bici) -> None:
        self.nombre = nombre
        self.bici = bici            # 🤝 conoce a su bici


class Garaje:
    def __init__(self) -> None:
        self.bicis: list[Bici] = []   # tiene bicis

    def guardar(self, bici: Bici) -> None:
        self.bicis.append(bici)


roja = Bici("roja")
lia = Ciclista("Lía", roja)
teo = Ciclista("Teo", roja)
garaje = Garaje()
garaje.guardar(roja)
print(f"{lia.nombre} y {teo.nombre} conocen la bici {roja.color}")
print(f"Rueda delantera: {roja.delantera.pulgadas} pulgadas")
print(f"Bicis en el garaje: {len(garaje.bicis)}")
```

```text
Lía y Teo conocen la bici roja
Rueda delantera: 20 pulgadas
Bicis en el garaje: 1
```

Fíjate en tres cosas:

- **Las ruedas** las crea la propia bici con `new Rueda()` o `Rueda()`. Nadie de fuera las da.
- **La bici roja** se crea fuera y se le pasa a Lía y a Teo. Los dos la conocen: es la misma bici.
- **El garaje** empieza vacío y guarda bicis que vienen de fuera. En Java, `new ArrayList<>()` crea una lista a la que se pueden añadir cosas con `add`; en Python se usa `[]` y `append`.

```mermaid
flowchart LR
    L["🧸 <b>Lía</b>"] -->|"🤝 conoce a"| B["🧸 <b>Bici roja</b>"]
    T["🧸 <b>Teo</b>"] -->|"🤝 conoce a"| B
    G["🧸 <b>Garaje</b>"] -->|"tiene"| B
    B -->|"🧱 está hecha de"| R["🧸 <b>Ruedas</b>"]
    class L,T,G proceso
    class B accion
    class R dato
```

```nodos
L:
  titulo: Lía
  texto: Conoce a la bici roja. Si Lía se va, la bici sigue existiendo.
T:
  titulo: Teo
  texto: Conoce a la misma bici. Dos objetos pueden conocer al mismo.
G:
  titulo: Garaje
  texto: Tiene una lista de bicis que vienen de fuera. Una bici puede salir del garaje y seguir existiendo.
B:
  titulo: La bici roja
  texto: Un solo objeto que conocen Lía y Teo y que guarda el garaje.
R:
  titulo: Las ruedas
  texto: La bici las crea al nacer. Son parte de la bici y no tienen sentido sin ella.
```

## ¿Herencia o «está hecho de»?

Una pregunta típica: ¿una bici **es una** rueda? No: **está hecha de** ruedas. Por eso `Bici` no es hija de `Rueda`; tiene ruedas como atributos. Usa herencia solo cuando la frase «es un» suene bien.

## Para recordar

- 🧱 «Está hecho de»: el objeto crea sus partes, que no tienen sentido sin él.
- «Tiene»: guarda objetos que vienen de fuera y pueden irse.
- 🤝 «Conoce a»: solo sabe dónde está el otro; cada uno vive por su cuenta.
- En código, las tres son atributos que señalan a otros objetos.
- Si «es un» suena mal, no uses herencia.

## Para saber más

- The Java Tutorials, [What Is an Object?](https://docs.oracle.com/javase/tutorial/java/concepts/object.html) (en inglés).
- Documentación de Python, [A Word About Names and Objects](https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects) (en inglés).
