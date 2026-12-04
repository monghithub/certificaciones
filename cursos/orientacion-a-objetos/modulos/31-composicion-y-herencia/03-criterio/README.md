# Composición o herencia: un criterio

## Objetivos de aprendizaje

- **3.1.3** Aplicar un criterio para elegir entre composición y herencia.

## Preguntas en orden

```mermaid
flowchart TB
    Q1{"❓ <b>¿Es de verdad un caso particular?</b><br/>«es un» en todas las situaciones"}
    Q2{"❓ <b>¿Se puede usar en lugar de la superclase?</b><br/>sin sorpresas para quien la usa"}
    Q3{"❓ <b>¿Controlas la superclase?</b><br/>tu código o pensada para heredar"}
    H["🧬 <b>Herencia</b>"]
    C["🧩 <b>Composición</b><br/>con delegación"]
    Q1 -->|"sí"| Q2
    Q1 -->|"no"| C
    Q2 -->|"sí"| Q3
    Q2 -->|"no"| C
    Q3 -->|"sí"| H
    Q3 -->|"no"| C
    class Q1,Q2,Q3 decision
    class H,C accion
```

```nodos
Q1:
  titulo: Relación «es un»
  texto: Un responsable es un empleado. Un coche no es un motor, aunque tenga uno.
Q2:
  titulo: Sustitución
  texto: Donde se espera la superclase, la subclase debe funcionar igual. Es el principio de sustitución de Liskov, que se ve a fondo en el nivel Experto.
Q3:
  titulo: Control de la superclase
  texto: Heredar de una clase ajena (HashMap, dict) ata tu subclase a detalles que no controlas.
H:
  concepto: herencia
C:
  concepto: delegacion
```

Si alguna respuesta es «no», compón. La recomendación habitual es **preferir la composición** y reservar la herencia para jerarquías propias con «es un» real.

## Herencia: cuándo sí

- **Jerarquías del dominio que controlas**, poco profundas: `Empleado` → `Responsable`.
- **Clases pensadas para heredar:** clases abstractas con métodos plantilla, como `CanalConRegistro`, o las que la documentación de la biblioteca indica que se extiendan (`UserDict` en Python, `AbstractList` en Java).
- **Implementar interfaces y protocolos** siempre es seguro: no hereda implementación.

## Composición: cuándo sí

- Reutilizar **parte** del comportamiento de otra clase.
- Combinar comportamientos que varían por separado: un canal con registro, con reintentos y con tope se compone envolviendo (patrón decorador, módulo de patrones) en lugar de crear una subclase por combinación.
- Poder **cambiar el colaborador** al ejecutar o en las pruebas.

## Una prueba rápida

Si al heredar tienes que **anular** métodos de la superclase (que lancen error o no hagan nada), la herencia es mentira: la subclase no es un caso particular. Compón.

## Puntos clave

- Hereda solo si hay «es un» real, la subclase sustituye a la superclase sin sorpresas y controlas la superclase.
- En la duda, compón: es más flexible y menos frágil.
- Implementar interfaces y protocolos es seguro porque no hereda implementación.
- Tener que anular métodos heredados indica que la herencia no encaja.
- Para combinar comportamientos opcionales, compón en lugar de multiplicar subclases.

## Referencias

- dev.java, [Inheritance](https://dev.java/learn/language/oop/inheritance/) e [Interfaces](https://dev.java/learn/language/oop/interfaces/).
- Documentación de Python, [`collections.UserDict`](https://docs.python.org/3/library/collections.html#collections.UserDict).
- En «Informática Básica»: [Sustitución de Liskov](/c/informatica-basica/modulo/01-principios-solid/03-sustitucion-de-liskov).
