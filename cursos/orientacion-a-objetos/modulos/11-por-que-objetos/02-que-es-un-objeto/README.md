# Qué es un objeto

## Objetivos de aprendizaje

- **1.1.2** Describir un objeto por su estado, su comportamiento y su identidad.

## Tres preguntas

Para describir un objeto basta responder a tres preguntas:

| Pregunta | Nombre | En la lámpara de la cocina |
|---|---|---|
| ¿Qué sabe? | **Estado** | Su lugar (`cocina`) y si está encendida |
| ¿Qué sabe hacer? | **Comportamiento** | Encender, apagar, describirse |
| ¿Quién es? | **Identidad** | Es *esa* lámpara, distinta de la del salón aunque las dos estén apagadas |

```mermaid
flowchart TB
    subgraph L["💡 <b>Lámpara de la cocina</b>"]
        E["🗂️ <b>Estado</b><br/>lugar = cocina, encendida = no"]
        C["⚙️ <b>Comportamiento</b><br/>encender, apagar, describir"]
        I["🔖 <b>Identidad</b><br/>este objeto y no otro"]
    end
    C -->|"lee y cambia"| E
    class E dato
    class C accion
    class I aviso
```

```nodos
L:
  concepto: objeto
E:
  concepto: estado-de-un-objeto
C:
  concepto: comportamiento-de-un-objeto
I:
  concepto: identidad-de-un-objeto
```

### Estado

El **estado** son los valores que el objeto guarda en un momento dado. La lámpara empieza apagada y pasa a encendida cuando alguien le pide que se encienda. El estado vive en los **atributos** del objeto, que se ven en el módulo siguiente.

### Comportamiento

El **comportamiento** es lo que el objeto sabe hacer: sus **métodos**. Un método puede consultar el estado (`describir`), cambiarlo (`encender`) o pedir algo a otros objetos. Lo importante es que el estado solo cambia a través del comportamiento: así la lámpara puede comprobar sus propias reglas.

### Identidad

Dos lámparas con el mismo estado (las dos en la cocina y apagadas) siguen siendo **dos objetos**. Si enciendes una, la otra no cambia. Los lenguajes dejan comprobar la identidad:

```java pestaña
Lampara a = new Lampara("cocina");
Lampara b = new Lampara("cocina");
System.out.println(a == b);   // false: mismo estado, objetos distintos
```

```python pestaña
a = Lampara("cocina")
b = Lampara("cocina")
print(a is b)   # False: mismo estado, objetos distintos
```

En Java, `==` entre objetos compara identidades. En Python se usa `is`, porque `==` compara valores. Qué significa que dos objetos «valgan lo mismo» se trata en el nivel Básico.

## Objetos del mundo real y objetos del programa

Los ejemplos con lámparas y cuentas ayudan a empezar, pero un objeto del programa no tiene por qué corresponder a una cosa física. También son objetos una lista de tareas, una conexión de red o una regla de descuento. La pregunta útil no es «¿esto existe en el mundo?», sino «¿hay datos y reglas que conviene mantener juntos?».

## Puntos clave

- Un objeto se describe por su estado, su comportamiento y su identidad.
- El estado son los valores de sus atributos; el comportamiento, sus métodos.
- El estado solo debería cambiar a través del comportamiento del propio objeto.
- Dos objetos con el mismo estado son objetos distintos: `==` en Java y `is` en Python comparan identidades.
- Un objeto no tiene que representar algo físico: basta con que reúna datos y reglas que van juntos.

## Referencias

- Oracle, [What Is an Object?](https://docs.oracle.com/javase/tutorial/java/concepts/object.html) (tutorial de Java).
- Documentación de Python, [Objects, values and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types).
