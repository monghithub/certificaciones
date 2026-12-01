# Qué y cómo probar

## Objetivos de aprendizaje

- **1.1** Explicar para qué sirven las pruebas automáticas.
- **1.2** Repartir las pruebas según la pirámide de pruebas.
- **1.3** Estructurar una prueba con preparar, actuar y comprobar.
- **1.4** Probar el comportamiento y no los detalles de implementación.

Los ejemplos del tema se han ejecutado con **pytest 9.2** y Python 3.12.

## Para qué sirven

Las pruebas automáticas permiten **cambiar el código con confianza**: si una refactorización o una función nueva rompe algo que funcionaba, una prueba falla antes de que llegue a producción. También documentan, con ejemplos ejecutables, qué hace el código.

## La pirámide de pruebas

La **pirámide de pruebas** la popularizó Mike Cohn en *Succeeding with Agile* (2009). Propone muchas pruebas pequeñas y rápidas en la base, y menos según se sube:

| Nivel | Qué prueba | Velocidad | Cuántas |
|---|---|---|---|
| **Unitarias** | Una función o una clase, aislada | Milisegundos | Muchas |
| **De integración** | El código con una pieza real: base de datos, ficheros, otro servicio | Segundos | Menos |
| **De extremo a extremo** | El sistema completo, como lo usa el usuario | Lentas y frágiles | Pocas |

Las de arriba dan más confianza en que todo está conectado, pero son más lentas, más caras de mantener y, cuando fallan, cuesta más encontrar el motivo. Que la definición exacta de «unitaria» varíe entre equipos importa menos que la idea: **muchas pruebas rápidas y pocas lentas**.

```mermaid
flowchart TB
    E2E[/"<b>Extremo a extremo</b><br/>pocas · lentas"\]
    INT[/"<b>De integración</b><br/>menos · con una pieza real · segundos"\]
    UNI[/"<b>Unitarias</b><br/>muchas · una función o una clase aislada · milisegundos"\]
    E2E ~~~ INT ~~~ UNI
    class E2E accion
    class INT componente
    class UNI idea
    class UNI foco
```

```nodos
E2E:
  titulo: De extremo a extremo
  texto: El sistema completo, como lo usa el usuario. Dan confianza en que todo está conectado, pero cuesta encontrar el motivo cuando fallan.
INT:
  concepto: prueba-de-integracion
UNI:
  concepto: prueba-unitaria
```

## Preparar, actuar y comprobar

Una buena prueba tiene tres partes claras:

```python
def test_total_suma_las_lineas(carrito):
    # Preparar
    carrito.anadir("lampara", Decimal("15"))
    # Actuar
    total = carrito.total()
    # Comprobar
    assert total == Decimal("55")
```

Y cumple algunas propiedades:

| Propiedad | Por qué |
|---|---|
| **Rápida** | Si tarda, nadie la ejecuta a menudo |
| **Aislada** | No depende de otras pruebas ni del orden en que se ejecutan |
| **Repetible** | Da el mismo resultado siempre: sin depender de la hora, del azar ni de la red |
| **Un motivo para fallar** | Cuando falla, el nombre y la aserción dicen qué se ha roto |

## Comportamiento, no implementación

Prueba **lo que hace** el código (sus entradas y salidas, sus efectos visibles), no **cómo lo hace**. Una prueba que comprueba qué métodos privados se llaman y en qué orden se rompe con cualquier refactorización, aunque el comportamiento no cambie: genera trabajo y desconfianza.

Prioriza los casos que importan: los **límites** (el cupón que se aplica a partir de 50 €: ¿qué pasa con 49,99 y con 50?), los **errores** esperados y las reglas de negocio.

## Puntos clave

- Las pruebas permiten cambiar el código con confianza y documentan su comportamiento.
- Pirámide de pruebas (Mike Cohn, 2009): muchas unitarias, menos de integración, pocas de extremo a extremo.
- Estructura cada prueba en preparar, actuar y comprobar.
- Las buenas pruebas son rápidas, aisladas y repetibles, y fallan por un solo motivo.
- Prueba el comportamiento, no la implementación, y céntrate en límites, errores y reglas.

## Referencias

- Martin Fowler, [Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html).
- Ham Vocke, [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html).
- [pytest](https://docs.pytest.org/en/stable/).
