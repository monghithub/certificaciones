# Versiones, LTS y JEP

## Objetivos de aprendizaje

- **1.1** Explicar la cadencia de versiones de Java y qué es una LTS.
- **1.2** Seguir las novedades a través de los JEP.
- **1.3** Distinguir una característica definitiva de una preliminar.
- **1.4** Escribir un programa con un fichero fuente compacto.

Todo el código del tema se ha compilado y ejecutado con **OpenJDK 25.0.5** (Temurin).

## Una versión cada seis meses

Desde Java 10 (2018), sale una versión nueva **cada seis meses**, en marzo y septiembre. Algunas son **LTS** (*Long-Term Support*), con soporte durante años; las demás se sustituyen por la siguiente a los seis meses.

Según la hoja de ruta de Oracle:

| Versión | Publicación | Tipo |
|---|---|---|
| 17 | Septiembre de 2021 | LTS |
| 21 | Septiembre de 2023 | LTS |
| 22 a 24 | Marzo de 2024 a marzo de 2025 | No LTS |
| 25 | Septiembre de 2025 | LTS |
| 26, 27 | Marzo y septiembre de 2026 | No LTS |
| 29 | Septiembre de 2027 (prevista) | LTS |

Las LTS son 8, 11, 17, 21 y 25, y Oracle prevé una nueva **cada dos años**. Para producción, lo habitual es quedarse en una LTS y actualizar de LTS en LTS.

## Los JEP

Cada cambio importante se describe en un **JEP** (*JDK Enhancement Proposal*) numerado en openjdk.org: su motivación, su diseño y la versión en que se entregó. Los de este tema:

| JEP | Característica | Versión definitiva |
|---|---|---|
| 286 | `var` | 10 |
| 361 | Expresiones switch | 14 |
| 378 | Bloques de texto | 15 |
| 394, 395 | `instanceof` con patrón, records | 16 |
| 409 | Clases selladas | 17 |
| 431, 440, 441, 444 | Colecciones secuenciadas, patrones de record, patrones en switch, hilos virtuales | 21 |
| 456 | Variables y patrones sin nombre (`_`) | 22 |
| 485 | Stream gatherers | 24 |
| 506, 511, 512, 513 | Valores con ámbito, importación de módulos, ficheros compactos, constructores flexibles | 25 |

## Características preliminares

Una **característica preliminar** (*preview*, JEP 12) está completa, pero **no es definitiva**: se publica para recoger opiniones y puede cambiar o desaparecer. Hay que activarla al compilar y al ejecutar con `--enable-preview`. Muchas de las de este tema pasaron por varias versiones preliminares antes de ser definitivas. En código de producción, usa solo características definitivas.

## Un programa sin clase

Con los **ficheros fuente compactos** (JEP 512, Java 25), un programa pequeño no necesita declarar la clase ni un `main` estático:

```java
void main() {
    var nombres = List.of("Ana", "Luis");
    for (var n : nombres) {
        IO.println("Hola, " + n);
    }
}
```

`java Hola.java` lo compila y ejecuta directamente, e imprime «Hola, Ana» y «Hola, Luis». La clase `IO` ofrece entrada y salida sencillas, y en estos ficheros los paquetes de `java.base` (como `java.util`) están disponibles sin importarlos. Es útil para aprender y para *scripts*; una aplicación sigue usando clases normales.

## Puntos clave

- Java publica cada seis meses; las LTS (8, 11, 17, 21 y 25) llegan cada dos años.
- Cada novedad se describe en un JEP con la versión en que se entregó.
- Las características preliminares exigen `--enable-preview` y pueden cambiar: no las uses en producción.
- Java 25 permite programas sin clase con `void main()` y la clase `IO`.

## Referencias

- Oracle, [Java SE Support Roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html).
- OpenJDK, [JEP 0: JEP index](https://openjdk.org/jeps/0) y [JEP 12: Preview Features](https://openjdk.org/jeps/12).
- OpenJDK, [JEP 512: Compact Source Files and Instance Main Methods](https://openjdk.org/jeps/512).
- OpenJDK, [JDK 25](https://openjdk.org/projects/jdk/25/).
