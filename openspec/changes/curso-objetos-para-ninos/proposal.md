## Why

El responsable pide los niveles de iniciación y básico de orientación a objetos con «vocabulario y simbología más simplificada, como para un niño de 10 años». El curso `orientacion-a-objetos` está escrito para adultos que ya programan: cuentas bancarias, paquetes, *name mangling*, contrato de `equals` y `hashCode`, notación UML. Decidió hacerlo con los **niveles 1 y 2** y como **versión infantil aparte**, sin tocar el curso actual.

## What Changes

- **Curso nuevo `objetos-para-ninos`** («Programación con objetos para niños»): dos niveles, *Empezamos* y *Básico*, para niños y niñas de unos 10 años.
- **Vocabulario sencillo:** se habla de tú, con frases cortas, comparaciones de la vida diaria (moldes y galletas, juguetes con botones, familias) y ejemplos de mascotas, robots y videojuegos. Cada palabra técnica aparece después de la palabra sencilla: «un **molde** (los programadores lo llaman *clase*)», para que el paso al curso de adultos sea natural.
- **Simbología propia y fija:** una leyenda de emojis que se usa igual en todo el curso (🍪 molde/clase, 🧸 objeto, 🎒 lo que sabe, 🎮 lo que hace, 🔒 secreto, 👪 es de la familia de…), y diagramas con palabras en las flechas («es un», «tiene», «está hecho de») en lugar de la notación UML (`+`, `-`, `#`, rombos y triángulos). La notación UML solo se nombra al final del nivel 2, como lo que «usan los mayores».
- **Código real y corto:** Java 25 y Python 3.15, como en el curso de adultos, pero con bloques de pocas líneas. En Java se usan los ficheros compactos de Java 25 (`void main()` sin `public static`), comprobados en la imagen fijada.
- **Menos contenido:** se quita lo que un niño no necesita (niveles de paquete, *name mangling*, contrato del hash, sobrecarga en profundidad) y se añade un módulo inicial de primeros pasos (mostrar mensajes, variables, «si» y «repetir», funciones), porque no se puede suponer que ya programe.
- **Prácticas ejecutadas** con el mismo método que el curso de adultos, y preguntas de repaso y de pequeñas historias («Lucía programa su juego…») con explicaciones amables.
- **Por etapas:** 1) curso, temario y nivel *Empezamos*; 2) nivel *Básico*. Cada una con su PR, CI y despliegue en atlas.

## Capabilities

### New Capabilities
- `curso-objetos-para-ninos`: el curso infantil, su temario y sus reglas de lenguaje y simbología.

## Impact

- `cursos/objetos-para-ninos/` (manifiesto, temario, reglas, módulos, bancos, glosario, prácticas) y la tabla de cursos del `README.md`.
- El curso `orientacion-a-objetos` no cambia. Sus lecciones no enlazan con el infantil ni al revés, salvo una línea final en el infantil que indica cuál es el siguiente paso.
- `fuentes_oficiales`: `dev.java`, `docs.oracle.com`, `openjdk.org`, `docs.python.org` y `peps.python.org`.
- Sin cambios en la consola.
