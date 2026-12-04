# Del problema a las clases

## Objetivos de aprendizaje

- **1.3.1** Modelar un caso sencillo: de los sustantivos y verbos del problema a clases y métodos.

## Empezar por el texto del problema

Antes de escribir código, describe el problema en una o dos frases y fíjate en las palabras:

> Quiero **listas de tareas** con nombre. En cada lista **añado tareas** con un título. Puedo **marcar una tarea como hecha** y **ver la lista** con las que quedan **pendientes**.

| En el texto | Candidato a | En el ejemplo |
|---|---|---|
| Sustantivos con datos propios | Clase | `ListaDeTareas`, `Tarea` |
| Datos de cada sustantivo | Atributo | nombre de la lista; título y si está hecha |
| Verbos | Método | `anadir`, `completar`, `mostrar` |
| Preguntas sobre el estado | Método de consulta | `pendientes`, `estaHecha` |

No todos los sustantivos son clases: «título» y «nombre» son simples textos, atributos de otra clase. Una buena pista es preguntarse si el sustantivo **tiene reglas o comportamiento propio**. Una tarea sí (se completa); su título no.

## A quién pertenece cada verbo

El verbo va en la clase que tiene los datos para hacerlo:

- **Completar** cambia si la tarea está hecha: es de `Tarea`.
- **Contar las pendientes** recorre todas las tareas: es de `ListaDeTareas`, que las conoce.
- **Añadir** crea una tarea y la guarda: es de `ListaDeTareas`.

```mermaid
flowchart LR
    subgraph L["📋 <b>ListaDeTareas</b>"]
        LA["🗂️ <b>nombre, tareas</b>"]
        LM["⚙️ <b>anadir, pendientes, mostrar</b>"]
    end
    subgraph T["✅ <b>Tarea</b>"]
        TA["🗂️ <b>titulo, hecha</b>"]
        TM["⚙️ <b>completar, estaHecha, describir</b>"]
    end
    LM -->|"crea y consulta"| TM
    class LA,TA dato
    class LM,TM accion
```

```nodos
L:
  concepto: clase
  texto: Conoce sus tareas y responde preguntas sobre el conjunto, como cuántas quedan.
LA:
  concepto: atributo
  texto: El nombre de la lista y la colección de tareas que contiene.
LM:
  concepto: metodo
  texto: Añade tareas, cuenta las pendientes y muestra la lista.
T:
  concepto: clase
  texto: Una tarea concreta con su título; sabe completarse y describirse.
TA:
  concepto: atributo
  texto: El título y si la tarea está hecha.
TM:
  concepto: metodo
  texto: Completar cambia su estado; estaHecha y describir lo consultan.
```

## Errores típicos al empezar

| Error | Síntoma | Mejor |
|---|---|---|
| **Una clase para todo** | `GestorDeTareas` con listas, tareas, menús y ficheros | Una clase por sustantivo con comportamiento |
| **Clases sin comportamiento** | `Tarea` solo con datos y la lógica fuera | Mover el verbo a la clase que tiene los datos |
| **Clases para cada palabra** | Una clase `Titulo` que solo guarda un texto | Un atributo; ya se convertirá en clase si gana reglas |

El modelo no tiene que ser perfecto a la primera. Empieza por lo mínimo que resuelve el caso y cámbialo cuando el problema crezca.

## Puntos clave

- Describe el problema en frases y localiza sustantivos, datos y verbos.
- Los sustantivos con comportamiento propio son candidatos a clase; sus datos, a atributos; los verbos, a métodos.
- Cada método va en la clase que tiene los datos necesarios.
- Evita la clase que lo hace todo y las clases que solo guardan datos.
- Empieza con el modelo mínimo y amplíalo cuando haga falta.

## Referencias

- dev.java, [Object-Oriented Programming Concepts](https://dev.java/learn/language/oop/classes/).
- Documentación de Python, [Classes](https://docs.python.org/3/tutorial/classes.html).
