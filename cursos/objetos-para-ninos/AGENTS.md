# Reglas del curso «Programación con objetos para niños»

Completan las reglas comunes de [AGENTS.md](../../AGENTS.md). Propuesta: `openspec/changes/archive/2026-12-03-curso-objetos-para-ninos`.

Es la versión infantil de los niveles Iniciación y Básico de [orientacion-a-objetos](../orientacion-a-objetos/). El responsable la pidió el 2026-12-03 «con vocabulario y simbología más simplificada, como para un niño de 10 años». Este curso **cambia el registro formal y técnico** del repositorio por uno cercano, y solo este curso.

## Lector

Un niño o una niña de unos 10 años que lee con soltura. Quizá ha jugado con un entorno de bloques, pero no ha escrito código. Puede estudiar solo o con un adulto al lado.

## Lenguaje

- Se habla de **tú**. Frases de 20 palabras como mucho y párrafos de tres frases como mucho.
- **Una idea nueva por apartado**, con un ejemplo antes de la definición.
- **Palabra sencilla primero, palabra técnica después**, en cursiva, la primera vez que aparece en cada lección: «un **molde** (los programadores lo llaman *clase*)». El glosario recoge las dos.
- Ejemplos de mascotas, robots, juegos, helados o el colegio. Nada de bancos, facturas, empleados ni impuestos.
- Sin marcas, personajes ni juegos de terceros. Los personajes de los ejemplos son inventados.
- Tablas de tres columnas como mucho.
- Si una comparación deja de valer en algún punto, se dice: «a diferencia de una galleta, …».
- Los errores se tratan como algo normal: «¡Ups! Java se queja. Vamos a leer qué dice».

## Simbología

La leyenda se presenta en la primera lección del módulo 12 y está en el glosario. Los diagramas solo usan estos símbolos:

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

Las flechas llevan siempre una palabra («es un», «tiene», «pide»). La notación UML solo aparece en la lección `25-objetos-que-se-conocen/02-dibujar-moldes`, comparada con estos dibujos. Otros emojis pueden ilustrar personajes (🐶, 🤖), pero no sustituyen a los de la leyenda.

## Java y Python

- Las mismas imágenes que el curso de adultos: `eclipse-temurin:25.0.5.1_2-jdk` y `python:3.15.2-slim`.
- Java en **ficheros compactos** de Java 25: `void main()` e `IO.println(...)`, sin `public static void main(String[] args)`.
- Python con anotaciones de tipos desde el módulo 13, presentadas como «pistas para quien lee».
- **`private` y los ficheros compactos:** en un fichero compacto todas las clases quedan dentro del mismo programa y `private` no impide el acceso desde `main` (comprobado en Java 25). Cuando un ejemplo enseña `private`, el molde va en su propio fichero (`Hucha.java`) y `main` en `Main.java`: `java Main.java` encuentra los dos.
- Bloques de 15 líneas como mucho, salvo en las prácticas. Nombres en español, sin tildes en los identificadores.
- Cada ejemplo en los dos lenguajes, en bloques consecutivos ```` ```java pestaña ```` y ```` ```python pestaña ````.

## Prácticas

Cada módulo termina con una práctica. Su código está en `practicas/<módulo>/` (`Main.java`, `main.py` y `salida.txt`, o `salida-java.txt` y `salida-python.txt`). Se ejecuta con `practicas/ejecutar.sh` y se copia a la lección con `practicas/incrustar.py`. Cada práctica termina con **retos**: cambios pequeños que el niño hace para ver qué pasa.

## Preguntas

- **Repaso:** al menos 10 por módulo, cortas y con explicaciones amables de dos o tres frases.
- **Historias:** el banco de escenario usa pequeñas historias con un personaje que programa algo («Lucía hace un juego de mascotas…»). Se mantiene la regla de la pista que decide la respuesta.
- `completar` con cinco líneas de código como mucho.

## Pendiente

Este curso no se ha probado todavía con niños. Hay que anotar en el journal lo que salga de esa prueba.
