# Elegir entre objetos y funciones

## Objetivos de aprendizaje

- **4.6.2** Elegir entre el estilo orientado a objetos y el funcional.

## Dos formas de organizar

| | Orientado a objetos | Funcional |
|---|---|---|
| Unidad | Objetos con estado y comportamiento | Funciones puras sobre datos inmutables |
| El estado | Encapsulado y cambiante, protegido por métodos | No cambia: cada paso produce datos nuevos |
| Variación | Polimorfismo: cada clase responde a su manera | Funciones que se pasan y se componen; coincidencia de patrones |
| Encaja con | Entidades con ciclo de vida y reglas (cuentas, pedidos) | Transformaciones de datos (informes, conversiones, cálculos) |

No son excluyentes. Java (desde Java 8) y Python combinan los dos, y el código moderno suele usar **objetos para el dominio** y **funciones para transformar datos**:

```java pestaña
// Objetos de valor inmutables + tubería funcional
int total = ventas.stream()
        .filter(delNorte)
        .mapToInt(Venta::importe)
        .map(iva21)
        .sum();                       // 6897
```

```python pestaña
# Objetos de valor inmutables + tubería funcional
total = sum(iva21(v.importe) for v in ventas if v.region == "norte")   # 6897
```

## El problema de la expresión

Cada estilo hace fácil una cosa y difícil la otra, como viste en el módulo de despacho:

```mermaid
flowchart LR
    subgraph OO["🧱 <b>Orientado a objetos</b>"]
        O1["➕ <b>Fácil: añadir tipos</b><br/>una clase nueva"]
        O2["😓 <b>Difícil: añadir operaciones</b><br/>tocar todas las clases"]
    end
    subgraph FN["🧮 <b>Funcional</b>"]
        F1["➕ <b>Fácil: añadir operaciones</b><br/>una función nueva"]
        F2["😓 <b>Difícil: añadir tipos</b><br/>tocar cada función"]
    end
    class O1,F1 accion
    class O2,F2 aviso
```

```nodos
OO:
  concepto: polimorfismo
  texto: Cada clase lleva su comportamiento. Añadir una clase no toca las demás.
O1:
  titulo: Añadir tipos
  texto: Con polimorfismo, una clase nueva con sus métodos basta.
O2:
  titulo: Añadir operaciones
  texto: Una operación nueva obliga a añadir un método en cada clase.
FN:
  concepto: coincidencia-de-patrones
  texto: Los datos son simples y las operaciones son funciones que los examinan.
F1:
  titulo: Añadir operaciones
  texto: Una función nueva con un match sobre los tipos.
F2:
  titulo: Añadir tipos
  texto: Un tipo nuevo obliga a revisar cada función (el compilador o el verificador avisan en jerarquías cerradas).
```

## Criterio

- **Estado que cambia con reglas** (una cuenta, un pedido): objeto que lo encapsule.
- **Transformar datos** sin estado (filtrar, agregar, convertir): funciones y tuberías sobre datos inmutables.
- **Comportamiento intercambiable de un solo método:** una función antes que una jerarquía de clases.
- **Muchas operaciones sobre un conjunto cerrado de tipos:** datos (`record`, `dataclass`) y coincidencia de patrones.
- **Muchos tipos con las mismas operaciones:** polimorfismo.

## Puntos clave

- Objetos: estado encapsulado y polimorfismo. Funciones: datos inmutables y transformaciones.
- Java y Python combinan los dos estilos; lo habitual es objetos para el dominio y funciones para transformar datos.
- La orientación a objetos facilita añadir tipos; el estilo funcional, añadir operaciones.
- Una función basta para un comportamiento intercambiable de un solo método.

## Referencias

- dev.java, [Lambda Expressions](https://dev.java/learn/language/fp/lambdas/).
- Documentación de Python, [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html).
