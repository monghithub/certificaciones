## Context

Segundo curso sin certificación detrás y primero dirigido a niños. Se reutiliza la estructura del curso `orientacion-a-objetos` (niveles como dominios, temario propio en `fuentes/`, pestañas Java | Python, prácticas en contenedores) para que la consola y la CI sirvan sin cambios.

## Decisiones

### Lector

Un niño o una niña de unos 10 años que lee con soltura y quizá ha jugado con un entorno de bloques, pero que no ha escrito código. Puede estudiar solo o con un adulto al lado.

### Reglas de lenguaje

- Se habla de tú. Frases de 20 palabras como mucho y párrafos de tres frases como mucho.
- Una idea nueva por apartado, siempre con un ejemplo antes de la definición.
- **Palabra sencilla primero, palabra técnica después**, en cursiva y una sola vez por lección: «un **molde** (los programadores lo llaman *clase*)». El glosario recoge las dos.
- Ejemplos de mascotas, robots, juegos, helados o el colegio. Nada de bancos, facturas, empleados ni impuestos.
- Sin marcas ni personajes de terceros (videojuegos, películas). Los personajes de los ejemplos son inventados.
- Las tablas tienen como mucho tres columnas.

### Simbología

Una leyenda fija, presentada en la primera lección y repetida en el glosario. Los diagramas solo usan estos símbolos y flechas con palabras:

| Símbolo | Significa | Palabra técnica |
|---|---|---|
| 🍪 | Molde para hacer objetos | Clase |
| 🧸 | Un objeto hecho con el molde | Objeto, instancia |
| 🎒 | Lo que el objeto sabe o guarda | Atributo, estado |
| 🎮 | Lo que el objeto sabe hacer | Método |
| 🏷️ | Etiqueta con nombre que apunta a un objeto | Variable, referencia |
| ✉️ | Pedirle algo a un objeto | Mensaje, llamada a método |
| 🔒 / 🔓 | Secreto / a la vista de todos | Privado / público |
| 👪 | «Es de la familia de» | Herencia |
| 📜 | Lista de promesas | Interfaz |
| 🤝 / 🧱 | «Conoce a» / «está hecho de» | Asociación / composición |

Las flechas de los diagramas llevan siempre una palabra («es un», «tiene», «pide»). La notación UML se presenta solo en la última lección del nivel 2, comparada con estos dibujos.

### Niveles y módulos

| Nivel | Dominio | Módulos |
|---|---|---|
| Empezamos | 1 | 11 primeros pasos con el código, 12 qué es un objeto, 13 moldes y objetos, 14 mi primer programa de objetos |
| Básico | 2 | 21 secretos de los objetos, 22 familias de clases, 23 mismo mensaje y respuestas distintas, 24 promesas y moldes a medio hacer, 25 objetos que se conocen, 26 comparar y presentar objetos |

El temario detallado está en `temario.md`.

### Código

- Java 25 y Python 3.15, con las mismas imágenes fijadas que el curso de adultos.
- Java en ficheros compactos (`void main()` e `IO.println`), comprobado en `eclipse-temurin:25.0.5.1_2-jdk` el 2026-12-03. Así el primer programa tiene tres líneas en lugar de cinco palabras mágicas.
- Python con anotaciones de tipos solo a partir del módulo 13, explicadas como «pistas para el lector».
- Bloques de 15 líneas como mucho. Nombres en español.

### Prácticas

Cada módulo termina con una práctica en `practicas/<módulo>/` que se ejecuta con `practicas/ejecutar.sh` (copiado del curso de adultos, sin JUnit) y se copia a la lección con `practicas/incrustar.py`. Cada práctica termina con un reto para que el niño cambie algo y vea qué pasa.

### Preguntas

- **Repaso:** al menos 10 por módulo, cortas, con explicaciones de dos o tres frases amables («Casi: …»).
- **Escenario:** pequeñas historias con un personaje que programa algo («Lucía hace un juego de mascotas…»). La regla de la «restricción que decide» se mantiene, adaptada.
- Sin `completar` con código largo: como mucho cinco líneas.

### Fuera de alcance

Todo lo del nivel Medio y Experto del curso de adultos, la sobrecarga en profundidad, los paquetes, el *name mangling* y el contrato del hash (la igualdad se enseña con `record` y `@dataclass`, que lo resuelven solos).

## Riesgos

- **Simplificar sin falsear:** una comparación puede enseñar algo incorrecto. Cada comparación se acompaña de dónde deja de valer cuando hace falta («a diferencia de una galleta, …»).
- **El registro del repositorio** es formal y técnico. Este curso lo cambia por decisión del responsable, y así lo declara su `AGENTS.md`.
- **Sin revisión infantil real:** conviene que un niño o una niña lo pruebe. Se anota como pendiente en el journal.
