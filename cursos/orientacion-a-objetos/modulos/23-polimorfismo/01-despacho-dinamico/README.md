# Despacho dinámico

## Objetivos de aprendizaje

- **2.3.1** Explicar el despacho dinámico de métodos.

## Un mensaje, varias respuestas

**Polimorfismo** significa que objetos de clases distintas responden al mismo mensaje, cada uno a su manera. Un programa de figuras pide el área sin saber si tiene un rectángulo o un triángulo:

```java pestaña
List<Figura> figuras = List.of(new Rectangulo(3, 4), new Cuadrado(5), new Triangulo(6, 3));
for (Figura f : figuras) {
    System.out.println(f.nombre() + " -> " + f.area());
}
```

```python pestaña
figuras: list[Figura] = [Rectangulo(3, 4), Cuadrado(5), Triangulo(6, 3)]
for f in figuras:
    print(f"{f.nombre()} -> {f.area()}")
```

La variable `f` está declarada como `Figura`, pero `f.area()` ejecuta el `area()` de la clase **real** del objeto: `Rectangulo`, `Cuadrado` o `Triangulo`. Esa elección, hecha al ejecutar, se llama **despacho dinámico**.

```mermaid
flowchart LR
    M["📞 <b>f.area()</b><br/>f declarada como Figura"] --> Q{"🔎 <b>¿Clase real del objeto?</b>"}
    Q -->|"Rectangulo"| R["📐 <b>Rectangulo.area</b><br/>ancho × alto"]
    Q -->|"Cuadrado"| C["🟦 <b>hereda Rectangulo.area</b>"]
    Q -->|"Triangulo"| T["🔺 <b>Triangulo.area</b><br/>base × altura / 2"]
    class M accion
    class Q decision
    class R,C,T proceso
```

```nodos
M:
  concepto: polimorfismo
  texto: El código que envía el mensaje no sabe qué figura concreta recibe.
Q:
  concepto: despacho-dinamico
R:
  concepto: sobrescritura
  texto: Rectangulo sobrescribe area() con su fórmula.
C:
  concepto: herencia
  texto: Cuadrado no sobrescribe area(); usa la de Rectangulo, su superclase.
T:
  concepto: sobrescritura
  texto: Triangulo sobrescribe area() con su propia fórmula.
```

## Por qué importa

Sin polimorfismo, el bucle tendría que preguntar el tipo de cada figura:

```java pestaña
// Sin polimorfismo: hay que tocar este código con cada figura nueva
if (f instanceof Rectangulo r) { area = r.ancho() * r.alto(); }
else if (f instanceof Triangulo t) { area = t.base() * t.altura() / 2; }
```

```python pestaña
# Sin polimorfismo: hay que tocar este código con cada figura nueva
if isinstance(f, Rectangulo):
    area = f.ancho * f.alto
elif isinstance(f, Triangulo):
    area = f.base * f.altura // 2
```

Con polimorfismo, añadir un `Pentagono` es escribir una clase nueva con su `area()`. El bucle **no cambia**. Es la base del principio abierto/cerrado, que se trata en el nivel Medio.

## Tipo declarado y clase real

| | Qué es | Quién lo usa |
|---|---|---|
| **Tipo declarado** | El de la variable: `Figura f` | El compilador de Java, para saber qué mensajes se pueden enviar |
| **Clase real** | La del objeto creado: `new Triangulo(...)` | El despacho, al ejecutar, para elegir el método |

En Java solo se pueden enviar los mensajes que tiene el tipo declarado: si `Triangulo` tuviera un método `hipotenusa()`, `f.hipotenusa()` no compilaría aunque el objeto sea un triángulo. En Python no hay comprobación previa: el mensaje se busca en el objeto al ejecutar.

## Puntos clave

- Polimorfismo: objetos de clases distintas responden al mismo mensaje cada uno a su manera.
- Despacho dinámico: al ejecutar se elige el método de la clase real del objeto, no el del tipo declarado.
- El código que usa la abstracción no cambia al añadir clases nuevas.
- En Java, el tipo declarado limita qué mensajes se pueden enviar; la clase real decide qué método se ejecuta.
- Las cadenas de `instanceof`/`isinstance` para decidir el comportamiento suelen indicar que falta polimorfismo.

## Referencias

- dev.java, [Polymorphism](https://dev.java/learn/language/oop/inheritance/polymorphism/).
- Oracle, [Polymorphism](https://docs.oracle.com/javase/tutorial/java/IandI/polymorphism.html).
- Documentación de Python, [Inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance).
