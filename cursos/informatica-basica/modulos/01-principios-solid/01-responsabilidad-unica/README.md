# Qué es SOLID y responsabilidad única

## Objetivos de aprendizaje

- **1.1** Situar el origen de SOLID y el problema que intenta resolver.
- **1.2** Enunciar el principio de responsabilidad única en términos de actores y razones para cambiar.
- **1.3** Detectar una clase con varias responsabilidades y separarlas.

## De dónde sale SOLID

Robert C. Martin reunió estos principios en su artículo *Design Principles and Design Patterns* (2000), que trata de cómo se «pudre» el software. Con cada cambio, el código se vuelve **rígido** (cuesta cambiarlo), **frágil** (se rompe en sitios inesperados), **inmóvil** (no se puede reutilizar) y **viscoso** (es más fácil hacer las cosas mal que bien). Hacia 2004, Michael Feathers ordenó las iniciales y acuñó el acrónimo **SOLID**:

| Letra | Principio | En una frase |
|---|---|---|
| **S** | Responsabilidad única (*Single Responsibility*) | Un módulo cambia por un solo motivo |
| **O** | Abierto/cerrado (*Open/Closed*) | Se amplía sin modificar lo que ya funciona |
| **L** | Sustitución de Liskov (*Liskov Substitution*) | Un subtipo se puede usar donde se espera el tipo base |
| **I** | Segregación de interfaces (*Interface Segregation*) | Nadie depende de métodos que no usa |
| **D** | Inversión de dependencias (*Dependency Inversion*) | Lo importante no depende de los detalles |

Los cinco persiguen lo mismo: **bajo acoplamiento y alta cohesión**, para que cambiar una parte del sistema no obligue a cambiar las demás. No son leyes: son heurísticas que se aplican cuando el coste de no hacerlo aparece.

## Responsabilidad única

La formulación clásica es: **un módulo debe tener una, y solo una, razón para cambiar**. «Hacer una sola cosa» es una lectura demasiado vaga (¿qué es «una cosa»?). Martin lo precisó en 2014: el principio va de **personas**. Las peticiones de cambio de un módulo deberían venir de **un único actor**: una persona o un grupo con una misma función de negocio.

Su ejemplo es una clase `Employee` con tres métodos:

- `calculatePay()`: lo especifica el departamento financiero.
- `reportHours()`: lo usan las operaciones.
- `save()`: lo decide el equipo técnico (la base de datos).

Tres actores, tres razones para cambiar en la misma clase. Si contabilidad pide cambiar cómo se cuentan las horas extra y ese cálculo se comparte con el informe de horas, el informe de operaciones cambia sin que nadie lo haya pedido.

## Un ejemplo: la factura que hace de todo

```java
class Factura {
    BigDecimal calcularTotal() { ... }        // reglas fiscales: las define Administración
    String generarPdf() { ... }               // diseño del documento: lo pide Marketing
    void guardar(Connection conexion) { ... } // persistencia: la decide el equipo técnico
}
```

Cada método cambia por un motivo distinto y a petición de gente distinta. Un cambio en el logotipo del PDF obliga a recompilar, probar y desplegar el cálculo de impuestos. Separado:

| Clase | Responsabilidad | Quién pide los cambios |
|---|---|---|
| `Factura` | Datos y reglas de cálculo del total | Administración |
| `FacturaPdf` | Representar la factura como PDF | Marketing |
| `RepositorioFacturas` | Guardar y leer facturas | Equipo técnico |

## Cómo detectarlo

- **El nombre necesita una «y»:** `ValidarYGuardarPedido`, `GestorFacturasEImpuestos`.
- **Los cambios vienen de reuniones distintas:** si dos peticiones de áreas diferentes tocan la misma clase, hay dos responsabilidades.
- **Imports de mundos distintos:** una clase que importa a la vez la biblioteca de PDF, JDBC y las reglas fiscales.
- **Pruebas difíciles:** para probar el cálculo hay que preparar una base de datos.

Responsabilidad única **no** significa una clase por método. Agrupar lo que cambia junto también es el principio: es la otra cara, la **cohesión**.

## Puntos clave

- Robert C. Martin reunió los principios en 2000; Michael Feathers acuñó el acrónimo SOLID hacia 2004.
- Los cinco buscan bajo acoplamiento y alta cohesión, frente a un código rígido, frágil, inmóvil y viscoso.
- Responsabilidad única: un módulo tiene una sola razón para cambiar.
- La «razón para cambiar» es un actor: la persona o grupo que pide los cambios.
- Se detecta por nombres con «y», cambios pedidos por áreas distintas e imports de mundos distintos.
- No es «una clase por método»: lo que cambia junto debe estar junto.

## Referencias

- Robert C. Martin, [The Single Responsibility Principle](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html) (2014).
- Robert C. Martin, [Solid Relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) (2020).
- Wikipedia, [SOLID](https://en.wikipedia.org/wiki/SOLID).
