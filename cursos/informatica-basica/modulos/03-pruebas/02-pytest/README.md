# Pruebas unitarias con pytest

## Objetivos de aprendizaje

- **2.1** Escribir pruebas con `assert` y comprobar excepciones.
- **2.2** Compartir la preparación con fixtures.
- **2.3** Probar varios casos con la parametrización.
- **2.4** Ejecutar y filtrar las pruebas.

## El código que se prueba

```python
@dataclass
class Carrito:
    lineas: dict[str, tuple[Decimal, int]] = field(default_factory=dict)

    def anadir(self, producto: str, precio: Decimal, cantidad: int = 1) -> None:
        if cantidad <= 0:
            raise ErrorDeCarrito("La cantidad debe ser positiva")
        _, actual = self.lineas.get(producto, (precio, 0))
        self.lineas[producto] = (precio, actual + cantidad)

    def total(self) -> Decimal:
        return sum((p * c for p, c in self.lineas.values()), Decimal("0"))

    def total_con_descuento(self, cupon: str | None) -> Decimal:
        total = self.total()
        if cupon == "DESCUENTO10" and total >= Decimal("50"):
            return (total * Decimal("0.9")).quantize(Decimal("0.01"))
        return total
```

## assert y excepciones

pytest descubre las funciones que empiezan por `test_` en ficheros `test_*.py` y usa el `assert` normal de Python: si falla, muestra los valores que intervienen.

```python
def test_cantidad_no_positiva_se_rechaza(carrito):
    with pytest.raises(ErrorDeCarrito, match="positiva"):
        carrito.anadir("libro", Decimal("20"), 0)
```

`pytest.raises` comprueba que se lanza la excepción esperada y, con `match`, que el mensaje contiene un texto.

## Fixtures

Una **fixture** prepara lo que una prueba necesita y se lo entrega como parámetro:

```python
@pytest.fixture
def carrito():
    c = Carrito()
    c.anadir("libro", Decimal("20"), 2)
    return c
```

Cada prueba que declara `carrito` recibe **uno nuevo** (por defecto, el alcance es la función), así que las pruebas no se influyen entre sí. Con `yield` en lugar de `return`, el código posterior se ejecuta al terminar, para limpiar. Con `scope="module"` o `scope="session"` se comparte entre varias pruebas, útil para recursos caros como una base de datos.

## Parametrización

Para probar el mismo comportamiento con varios datos, en lugar de copiar la prueba:

```python
@pytest.mark.parametrize("cupon, esperado", [
    (None, Decimal("40")),
    ("DESCUENTO10", Decimal("40")),     # por debajo de 50: sin descuento
    ("OTRO", Decimal("40")),
])
def test_cupon_por_debajo_del_minimo(carrito, cupon, esperado):
    assert carrito.total_con_descuento(cupon) == esperado
```

Cada tupla es un caso independiente: si falla uno, los demás se siguen ejecutando y el informe dice cuál falló.

## Ejecutar

| Orden | Para qué |
|---|---|
| `pytest` | Ejecuta todas las pruebas |
| `pytest -q` | Salida resumida |
| `pytest tests/test_carrito.py::test_total_suma_las_lineas` | Una prueba concreta |
| `pytest -k cupon` | Solo las pruebas cuyo nombre contiene «cupon» |
| `pytest -x` | Se detiene en el primer fallo |
| `pytest --lf` | Repite solo las que fallaron la última vez |

Con los ficheros de este tema, `pytest -q` ejecutó 12 pruebas (unitarias, con dobles y una de integración) en menos de 4 segundos.

## Puntos clave

- pytest usa el `assert` de Python y descubre `test_*` automáticamente.
- `pytest.raises` comprueba excepciones y su mensaje.
- Las fixtures preparan dependencias; por defecto, una nueva por prueba. `yield` permite limpiar.
- `@pytest.mark.parametrize` convierte una prueba en varios casos independientes.
- `-k`, `-x` y `--lf` agilizan el día a día.

## Referencias

- pytest, [How to write and report assertions](https://docs.pytest.org/en/stable/how-to/assert.html).
- pytest, [How to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html).
- pytest, [How to parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html).
