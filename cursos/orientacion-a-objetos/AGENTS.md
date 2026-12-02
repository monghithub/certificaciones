# Reglas del curso «Programación orientada a objetos»

Completan las reglas comunes de [AGENTS.md](../../AGENTS.md). Propuesta: `openspec/changes/curso-orientacion-a-objetos`.

## Temario y fuentes

- **No hay guía oficial de examen.** `fuentes/dominio-N.md` es el temario propio de cada nivel, con el formato de las guías (`Task Statement N.M`, objetivos `N.M.K`) para trazar preguntas y lecciones.
- **Fuentes oficiales:** documentación de Java (`dev.java`, `docs.oracle.com`, JEP en `openjdk.org`) y de Python (`docs.python.org`, PEP en `peps.python.org`). Para UML, la especificación del OMG (`omg.org`); para las pruebas en Java, la guía de JUnit (`junit.org`). Los libros clásicos se citan como lectura, sin copiar ejemplos ni ejercicios.

## Niveles

| Nivel | Dominio | Módulos | Lector |
|---|---|---|---|
| Iniciación | 1 | `1x-*` | Sabe usar variables, condiciones, bucles y funciones |
| Básico | 2 | `2x-*` | Ha hecho la iniciación |
| Medio | 3 | `3x-*` | Escribe clases con soltura |
| Experto | 4 | `4x-*` | Diseña sistemas orientados a objetos |

## Java y Python

- **Versiones fijas:** Java 25 (LTS, `eclipse-temurin:25.0.5.1_2-jdk`) y Python 3.15 (`python:3.15.2-slim`), comprobadas el 2026-12-02.
- Cada ejemplo va en los dos lenguajes y sobre el mismo caso, en bloques consecutivos ```` ```java pestaña ```` y ```` ```python pestaña ````: la consola los muestra en pestañas.
- Si un mecanismo no existe igual en los dos, se dice y se da la alternativa idiomática.
- Java sin funciones en vista previa. Python con anotaciones de tipos.

## Prácticas

- Las prácticas que necesitan otra orden (compilar varios ficheros, lanzar pruebas) traen `java.sh` o `python.sh`. JUnit se descarga una vez en `practicas/.cache/` (no versionada) y se comprueba su SHA-256.
- Cada módulo termina con una lección de práctica. Su código está en `practicas/<módulo>/` (`Main.java`, `main.py` y `salida.txt`) y se ejecuta con `practicas/ejecutar.sh`, que compara la salida de los dos lenguajes con `salida.txt`.
- La salida que muestra una lección es la obtenida al ejecutarlo. Antes de cambiar una práctica, se vuelve a ejecutar.

## Enlaces con «Informática Básica»

SOLID, patrones de diseño, pruebas, código limpio y DDD ya existen en «Informática Básica». Los niveles Medio y Experto enlazan con ellos y solo profundizan en lo propio de la orientación a objetos. Los enlaces usan la ruta de la consola (`/c/informatica-basica/modulo/<módulo>/<lección>`), porque la consola no reescribe los enlaces relativos entre cursos.
