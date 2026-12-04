# Liskov y los contratos

## Objetivos de aprendizaje

- **4.1.1** Aplicar el principio de sustitución de Liskov y los contratos.

## Que compile no basta

El compilador de Java acepta un `Cuadrado` donde se espera un `Rectangulo` si hereda de él. Pero **ser subtipo para el compilador** no garantiza **comportarse** como el tipo base. El **principio de sustitución de Liskov** (Barbara Liskov, 1987) lo exige: un subtipo debe poder usarse donde se espera su tipo base **sin romper lo que este promete**.

## El contrato de un método

| Parte | Qué es | Ejemplo en `Rectangulo.setAncho` |
|---|---|---|
| **Precondición** | Lo que el método exige al llamarlo | El ancho es positivo |
| **Postcondición** | Lo que garantiza al terminar | El ancho es el nuevo y **el alto no cambia** |
| **Invariante** | Lo que el objeto cumple siempre | Ancho y alto positivos |

Para respetar Liskov, una subclase que sobrescribe un método:

- **no puede exigir más** (precondiciones iguales o más débiles);
- **no puede garantizar menos** (postcondiciones iguales o más fuertes);
- **mantiene los invariantes** de la superclase;
- no lanza excepciones nuevas que quien usa la superclase no espera.

## El cuadrado que sorprende

```java pestaña
class Cuadrado extends Rectangulo {
    @Override
    void setAncho(int ancho) {     // rompe la postcondición: también cambia el alto
        this.ancho = ancho;
        this.alto = ancho;
    }
}

static String duplicarAncho(Rectangulo r) {
    int antes = r.area();
    r.setAncho(r.ancho * 2);       // quien llama espera que el área se duplique
    return antes + " -> " + r.area();
}
// Rectángulo 2x3: 6 -> 12   Cuadrado 3: 9 -> 36
```

```python pestaña
class Cuadrado(Rectangulo):
    def set_ancho(self, ancho: int) -> None:   # rompe la postcondición: también cambia el alto
        self.ancho = ancho
        self.alto = ancho

def duplicar_ancho(r: Rectangulo) -> str:
    antes = r.area()
    r.set_ancho(r.ancho * 2)                   # quien llama espera que el área se duplique
    return f"{antes} -> {r.area()}"
# Rectángulo 2x3: 6 -> 12   Cuadrado 3: 9 -> 36
```

Es la salida real de la práctica. Matemáticamente un cuadrado es un rectángulo, pero no se comporta como el **rectángulo mutable** de este programa.

```mermaid
flowchart LR
    U["🧑‍💻 <b>Código que usa Rectangulo</b><br/>confía en el contrato"] -->|"setAncho"| R["📐 <b>Rectangulo</b><br/>el alto no cambia"]
    U -->|"setAncho"| C["⏹️ <b>Cuadrado</b><br/>cambia también el alto"]
    C -.->|"rompe la postcondición"| X["⚠️ <b>Sorpresa</b><br/>9 → 36 en vez de 18"]
    class U accion
    class R dato
    class C proceso
    class X aviso
```

```nodos
U:
  concepto: contrato
  texto: El código que recibe un Rectangulo solo conoce lo que el contrato promete.
R:
  titulo: Rectangulo
  texto: Su setAncho garantiza que el alto no cambia.
C:
  concepto: principio-de-liskov
  texto: Hereda de Rectangulo pero cambia lo que garantiza setAncho. No es sustituible.
X:
  titulo: Fallo de sustitución
  texto: El código correcto para rectángulos falla con cuadrados sin que nadie lo haya cambiado.
```

## Soluciones

- **Inmutabilidad:** si los rectángulos no se modifican (`record`, `dataclass(frozen=True)`), un cuadrado sí es un rectángulo válido.
- **Sin herencia:** `Cuadrado` y `Rectangulo` como clases hermanas que cumplen una interfaz `Forma` con `area()`.
- **Pruebas del contrato:** ejecutar las mismas pruebas de la superclase contra cada subclase detecta las violaciones.

## Puntos clave

- Liskov: un subtipo debe poder sustituir a su tipo base sin romper lo que este promete.
- El contrato de un método son sus precondiciones, postcondiciones e invariantes.
- Una subclase no puede exigir más, garantizar menos ni romper los invariantes.
- El cuadrado mutable que hereda del rectángulo mutable viola Liskov aunque compile.
- Se corrige con objetos inmutables, con clases hermanas bajo una interfaz o detectándolo con pruebas del contrato.

## Referencias

- dev.java, [Polymorphism](https://dev.java/learn/language/oop/inheritance/polymorphism/).
- En «Informática Básica»: [Sustitución de Liskov](/c/informatica-basica/modulo/01-principios-solid/03-sustitucion-de-liskov).
