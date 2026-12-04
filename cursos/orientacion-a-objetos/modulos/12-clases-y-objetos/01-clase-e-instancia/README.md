# Clase e instancia

## Objetivos de aprendizaje

- **1.2.1** Distinguir una clase de sus instancias.

## La clase describe; la instancia existe

Una **clase** es la definición de un tipo de objeto: qué datos guarda y qué sabe hacer. Una **instancia** es un objeto concreto creado a partir de esa clase, con su propio estado. De una clase se crean tantas instancias como haga falta.

| | Clase | Instancia |
|---|---|---|
| Qué es | Una definición en el código | Un objeto en memoria mientras el programa se ejecuta |
| Cuántas hay | Una por tipo | Las que se creen: cero, una o miles |
| Ejemplo | `Cuenta` | La cuenta de Ana con 65 € y la de Luis con 0 € |
| Tiene estado | No (describe qué estado tendrán) | Sí, el suyo |

```mermaid
flowchart LR
    C["📐 <b>Clase Cuenta</b><br/>titular, saldo, ingresar, retirar"]
    A["💳 <b>Cuenta de Ana</b><br/>saldo 6500"]
    B["💳 <b>Cuenta de Luis</b><br/>saldo 0"]
    C -->|"new / llamada"| A
    C -->|"new / llamada"| B
    class C proceso
    class A,B dato
```

```nodos
C:
  concepto: clase
A:
  concepto: instancia
  texto: Instancia de Cuenta con su propio saldo. Cambiarlo no afecta a la de Luis.
B:
  concepto: instancia
  texto: Otra instancia de la misma clase, con su propio estado.
```

## Definir una clase y crear instancias

```java pestaña
class Cuenta {
    String titular;
    int saldo;
}

Cuenta ana = new Cuenta();     // new crea la instancia
Cuenta luis = new Cuenta();
```

```python pestaña
class Cuenta:
    pass   # una clase vacía, de momento

ana = Cuenta()     # llamar a la clase crea la instancia
luis = Cuenta()
```

Diferencias que conviene ver ya:

- **Crear:** Java usa la palabra `new`; en Python se llama a la clase como si fuera una función.
- **Tipo de la variable:** en Java la variable declara su tipo (`Cuenta ana`). En Python no hace falta, aunque se puede anotar (`ana: Cuenta = Cuenta()`).
- **Convenciones de nombres:** en los dos lenguajes las clases van en `PascalCase` (`ListaDeTareas`) y las variables en minúscula (`camelCase` en Java, `snake_case` en Python).

## Una analogía con límites

Se suele decir que la clase es el «molde» y la instancia, la «galleta». Sirve para empezar, pero tiene un límite: en Python la propia clase también es un objeto que existe mientras el programa se ejecuta, y en los dos lenguajes las clases pueden tener datos compartidos por todas sus instancias. Esos detalles se ven en el nivel Básico.

## Puntos clave

- La clase define qué datos y qué comportamiento tendrá un tipo de objeto.
- La instancia es un objeto concreto con su propio estado.
- Java crea instancias con `new Cuenta()`; Python, llamando a la clase: `Cuenta()`.
- Las clases se nombran en `PascalCase` en los dos lenguajes.

## Referencias

- dev.java, [Creating Classes](https://dev.java/learn/language/oop/classes-objects/creating-classes/) y [Creating Objects](https://dev.java/learn/language/oop/classes-objects/creating-objects/).
- Documentación de Python, [Class Objects](https://docs.python.org/3/tutorial/classes.html#class-objects) e [Instance Objects](https://docs.python.org/3/tutorial/classes.html#instance-objects).
- PEP 8, [Naming Conventions](https://peps.python.org/pep-0008/#naming-conventions).
