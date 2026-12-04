# Objetos que colaboran

## Objetivos de aprendizaje

- **1.1.3** Explicar cómo colaboran los objetos enviándose mensajes.

## Mensajes

Un programa orientado a objetos no es un objeto enorme, sino varios objetos pequeños que **se piden cosas**. Esa petición se llama **mensaje**: el objeto emisor nombra al receptor, la operación y los datos que necesita. En Java y en Python se escribe igual, como una llamada a un método:

```java pestaña
lampara.encender();          // receptor.mensaje(argumentos)
cuenta.ingresar(1500);
```

```python pestaña
lampara.encender()           # receptor.mensaje(argumentos)
cuenta.ingresar(1500)
```

El emisor no necesita saber **cómo** hace el receptor su trabajo, solo **qué** le puede pedir. Así cada objeto puede cambiar su forma de trabajar por dentro sin que los demás se enteren.

## Un ejemplo: el interruptor

Un interruptor conoce una lámpara y, al pulsarlo, le pide que cambie. El interruptor no toca el atributo `encendida`: pregunta y pide.

```mermaid
flowchart LR
    U["🧑 <b>Persona</b>"] -->|"1. pulsar()"| I["🔘 <b>Interruptor</b>"]
    I -->|"2. estaEncendida()"| L["💡 <b>Lámpara</b>"]
    L -.->|"3. no"| I
    I -->|"4. encender()"| L
    class U accion
    class I proceso
    class L dato
```

```nodos
U:
  titulo: Persona
  texto: Desde fuera del programa, el código principal envía el primer mensaje.
I:
  titulo: Interruptor
  texto: Conoce a una lámpara. Al pulsarlo, le pregunta su estado y le pide el cambio.
  seccion: 11-por-que-objetos/04-practica
L:
  concepto: objeto
  texto: La lámpara es la única que cambia su estado; responde a los mensajes estaEncendida, encender y apagar.
```

Fíjate en el reparto:

- La **lámpara** decide cómo encenderse. Si mañana tiene que comprobar que no es de día, solo cambia ella.
- El **interruptor** decide qué hacer al pulsarlo. Si mañana cambia a «mantener pulsado para atenuar», solo cambia él.
- Ninguno conoce los atributos del otro.

## Cuándo un mensaje es bueno

Un buen mensaje expresa **qué** quiere el emisor en el idioma del problema: `encender()`, `ingresar(1500)`, `completar()`. Si el emisor necesita leer varios datos del receptor para decidir y luego escribirlos, probablemente esa decisión pertenece al receptor. Esta idea («pide, no preguntes») se desarrolla en el nivel Medio.

## Puntos clave

- Los objetos colaboran enviándose mensajes: `receptor.metodo(argumentos)`.
- El emisor sabe qué puede pedir, no cómo lo hace el receptor.
- Cada objeto cambia su propio estado; los demás solo le piden cosas.
- Un buen mensaje habla del problema (`encender`), no de los datos internos (`ponerEncendidaATrue`).

## Referencias

- Oracle, [What Is an Object?](https://docs.oracle.com/javase/tutorial/java/concepts/object.html) (tutorial de Java).
- dev.java, [Calling Methods and Constructors](https://dev.java/learn/language/oop/classes-objects/calling-methods-constructors/).
