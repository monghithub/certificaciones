# TDD y cobertura

## Objetivos de aprendizaje

- **5.1** Aplicar el ciclo rojo, verde y refactorizar.
- **5.2** Interpretar la cobertura de código y sus límites.
- **5.3** Usar las pruebas de mutación para medir la calidad de las pruebas.

## TDD

El **desarrollo guiado por pruebas** (TDD) lo desarrolló Kent Beck a finales de los noventa, como parte de la Programación Extrema. Repite tres pasos en ciclos cortos:

1. **Rojo:** escribe una prueba para el siguiente trozo de funcionalidad. Falla, porque aún no existe.
2. **Verde:** escribe el código mínimo para que pase.
3. **Refactorizar:** mejora la estructura del código nuevo y del anterior, con las pruebas en verde como red de seguridad.

Martin Fowler añade un paso previo que se olvida a menudo: **escribir primero una lista de casos de prueba** y elegir en cada ciclo el que más haga avanzar el diseño.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Lista: casos de prueba
    Lista --> Rojo: elige el siguiente caso
    Rojo --> Verde: código mínimo
    Verde --> Refactorizar: pruebas en verde
    Refactorizar --> Lista: siguiente ciclo
```

```nodos
Lista:
  titulo: Lista de casos
  texto: El paso previo que propone Fowler. En cada ciclo se elige el caso que más haga avanzar el diseño.
Rojo:
  titulo: Rojo
  texto: Una prueba nueva que falla porque la funcionalidad aún no existe.
Verde:
  titulo: Verde
  texto: El código mínimo para que la prueba pase, sin adelantarse.
Refactorizar:
  concepto: tdd
```

Ventajas: el código nace con pruebas, el diseño tiende a ser más fácil de probar (dependencias inyectadas) y cada paso es pequeño. No sustituye a pensar el diseño: es una forma de hacerlo en pasos verificables.

## Cobertura

La **cobertura** mide qué parte del código ejecutan las pruebas. Con `pytest-cov`:

```bash
pytest --cov=. --cov-report=term-missing
```

En este tema, la batería alcanzó el **100 %** en `carrito.py` y `notificaciones.py`. Útil para **encontrar código sin probar**, pero engañosa como objetivo. Experimento: se cambió el descuento del 10 % al **50 %** (un error) y se ejecutó solo esta prueba:

```python
def test_sin_comprobar_nada():
    c = Carrito()
    c.anadir("libro", Decimal("60"))
    c.total_con_descuento("DESCUENTO10")   # ejecuta el descuento, pero no comprueba el resultado
```

**La prueba pasó** y `carrito.py` quedó al **89 %** de cobertura, con la línea del descuento contada como cubierta. Ejecutar una línea no es comprobarla. Fowler lo resume citando a Brian Marick: si la cobertura se convierte en un objetivo, es demasiado fácil alcanzarla con pruebas de poca calidad, y el caso extremo son las pruebas sin aserciones.

Usa la cobertura como **linterna** (qué no está probado) y no como **meta** (un porcentaje obligatorio).

## Pruebas de mutación

Las **pruebas de mutación** miden si las pruebas **detectan errores**: una herramienta introduce pequeños cambios en el código (cambiar `>=` por `>`, `0.9` por otro valor, borrar una línea) y ejecuta las pruebas con cada **mutante**.

- Si alguna prueba falla, el mutante queda **eliminado**: las pruebas detectan ese error.
- Si todas pasan, el mutante **sobrevive**: hay un error que las pruebas no ven.

En el experimento anterior, el cambio al 50 % es exactamente un mutante que la prueba sin aserción deja sobrevivir, y que `test_cupon_aplica_a_partir_de_50` elimina. En Python existen herramientas como *mutmut*; en Java, *PIT*. Son lentas (ejecutan la batería muchas veces), así que se suelen aplicar al código más crítico.

## Puntos clave

- TDD: rojo, verde, refactorizar, en ciclos cortos y empezando por una lista de casos.
- La cobertura dice qué código se ejecuta, no si se comprueba.
- Una prueba sin aserciones puede dar cobertura a un error.
- Usa la cobertura para encontrar huecos, no como objetivo numérico.
- Las pruebas de mutación miden si las pruebas detectan cambios en el código.

## Referencias

- Martin Fowler, [Test Driven Development](https://martinfowler.com/bliki/TestDrivenDevelopment.html).
- Martin Fowler, [Test Coverage](https://martinfowler.com/bliki/TestCoverage.html).
- [pytest-cov](https://pytest-cov.readthedocs.io/en/latest/).
- Wikipedia, [Mutation testing](https://en.wikipedia.org/wiki/Mutation_testing).
