# Segregación de interfaces

## Objetivos de aprendizaje

- **4.1** Enunciar el principio de segregación de interfaces.
- **4.2** Dividir una interfaz grande según lo que usa cada cliente.
- **4.3** Distinguir segregación de interfaces de responsabilidad única.

## El principio

**Ningún cliente debe verse obligado a depender de métodos que no usa.** Cuando una interfaz es grande y general, cada cambio en ella afecta a todos sus clientes, aunque no usen el método que ha cambiado, y quien la implementa tiene que escribir métodos que no le corresponden.

## El ejemplo de la impresora multifunción

```java
interface Maquina {
    void imprimir(String doc);
    String escanear();
    void enviarFax(String numero, String doc);
}

class ImpresoraBasica implements Maquina {
    public void imprimir(String d) { System.out.println("Imprimiendo " + d); }
    public String escanear() { throw new UnsupportedOperationException(); }        // no sabe escanear
    public void enviarFax(String n, String d) { throw new UnsupportedOperationException(); }
}
```

La impresora básica se ve obligada a «implementar» métodos que no puede cumplir, lo que además incumple el principio de Liskov: un cliente de `Maquina` no puede fiarse de `escanear()`. Separando por capacidades:

```java
interface Impresora { void imprimir(String doc); }
interface Escaner { String escanear(); }

class Multifuncion implements Impresora, Escaner {
    public void imprimir(String d) { System.out.println("Imprimiendo " + d); }
    public String escanear() { return "escaneado"; }
}

class ImpresoraBasica implements Impresora {
    public void imprimir(String d) { System.out.println("Imprimiendo " + d); }
}
```

Ahora el código que solo imprime recibe una `Impresora`, y cualquier máquina que imprima sirve. Un cambio en la interfaz de escaneo no afecta a quien solo imprime.

## Cómo dividir

Se divide **según los clientes**, no según la implementación:

| Señal | Qué hacer |
|---|---|
| Implementaciones que lanzan «no soportado» o dejan métodos vacíos | Separar la capacidad en otra interfaz |
| Cada cliente usa un subconjunto distinto de métodos | Una interfaz por grupo de uso |
| Un cambio en un método obliga a recompilar o revisar clientes que no lo usan | Separar ese método |

En Python el principio se aplica igual con protocolos pequeños: una función que solo necesita `leer()` debería pedir un protocolo con `leer()`, no una clase entera.

## Segregación de interfaces frente a responsabilidad única

Se parecen, pero miran desde lados distintos:

- **Responsabilidad única** mira la **clase**: ¿cuántos actores piden cambios en ella?
- **Segregación de interfaces** mira a los **clientes**: ¿cada uno depende solo de lo que usa?

Una clase con una sola responsabilidad puede ofrecer varias interfaces a clientes distintos (por ejemplo, una de lectura y otra de escritura sobre el mismo repositorio).

## Puntos clave

- Ningún cliente debe depender de métodos que no usa.
- Las interfaces grandes obligan a implementar métodos imposibles y propagan cambios innecesarios.
- Se divide según el uso de los clientes, en interfaces pequeñas por capacidad.
- Métodos que lanzan «no soportado» son la señal más clara (y suelen romper también Liskov).
- Responsabilidad única mira la clase; segregación de interfaces, a sus clientes.

## Referencias

- Wikipedia, [Interface segregation principle](https://en.wikipedia.org/wiki/Interface_segregation_principle).
- Python, [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol).
