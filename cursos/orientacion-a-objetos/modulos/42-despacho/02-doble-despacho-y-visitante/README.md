# Doble despacho y visitante

## Objetivos de aprendizaje

- **4.2.2** Aplicar el doble despacho y el patrón visitante.

## Añadir operaciones sin tocar las clases

Una jerarquía de formas estable (`Rect`, `Circulo`, `Tri`) necesita cada vez más operaciones: exportar a JSON, dibujar, calcular el perímetro… Añadir cada una como método obliga a tocar todas las clases. El **visitante** pone cada operación en **su propia clase**, con un método por tipo de forma:

```java
interface Visitante<R> {
    R visitar(Rect r);
    R visitar(Circulo c);
    R visitar(Tri t);
}

class AJson implements Visitante<String> {
    public String visitar(Rect r) { return "{\"rect\":[" + r.ancho() + "," + r.alto() + "]}"; }
    public String visitar(Circulo c) { return "{\"circulo\":" + c.radio() + "}"; }
    public String visitar(Tri t) { return "{\"tri\":[" + t.base() + "," + t.altura() + "]}"; }
}
```

## El doble despacho

¿Cómo se elige `visitar(Rect)` si solo tenemos una `Forma`? Con **dos** llamadas polimórficas:

```java
record Rect(int ancho, int alto) implements Forma {
    public <R> R aceptar(Visitante<R> v) {
        return v.visitar(this);      // aquí this es un Rect: el compilador elige visitar(Rect)
    }
}

forma.aceptar(json);                 // 1.er despacho: por la clase real de forma
```

1. `forma.aceptar(json)` se despacha por la clase real de la forma: se ejecuta `Rect.aceptar`.
2. Dentro, `v.visitar(this)` se despacha por la clase real del visitante (`AJson`), y la sobrecarga elige `visitar(Rect)` porque, ahí, el tipo de `this` es `Rect`.

```mermaid
flowchart LR
    M["📞 <b>forma.aceptar(json)</b>"] -->|"1.er despacho: forma es Rect"| A["📐 <b>Rect.aceptar</b>"]
    A -->|"2.º despacho: v es AJson"| V["🧾 <b>AJson.visitar(Rect)</b>"]
    class M accion
    class A,V proceso
```

```nodos
M:
  concepto: doble-despacho
A:
  titulo: aceptar en la forma concreta
  texto: Cada forma implementa aceptar llamando a visitar(this), donde this tiene su tipo concreto.
V:
  concepto: patron-visitante
  texto: El visitante concreto tiene un método por forma; la combinación de los dos despachos elige el correcto.
```

## Cuándo usarlo

| Se añaden a menudo… | Mejor |
|---|---|
| **Operaciones**, con la jerarquía estable | Visitante (o coincidencia de patrones) |
| **Clases**, con las operaciones estables | Métodos polimórficos normales |

Es el «problema de la expresión»: la orientación a objetos facilita añadir clases; el visitante y la coincidencia de patrones, añadir operaciones. En Python el visitante es poco frecuente: `singledispatch` o `match` resuelven lo mismo con menos código, como en la práctica.

## Puntos clave

- El visitante pone cada operación nueva en su propia clase, con un método por tipo de la jerarquía.
- Funciona por doble despacho: `forma.aceptar(v)` y, dentro, `v.visitar(this)`.
- Conviene cuando la jerarquía es estable y se añaden operaciones a menudo.
- Si se añaden clases a menudo, cada una obliga a tocar todos los visitantes.
- En Python, `singledispatch` y `match` suelen sustituirlo.

## Referencias

- En «Informática Básica»: [Patrones de comportamiento](/c/informatica-basica/modulo/02-patrones-de-diseno/04-comportamiento).
- dev.java, [Interfaces](https://dev.java/learn/language/oop/interfaces/).
