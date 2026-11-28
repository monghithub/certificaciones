# Asincronía y pruebas

## Objetivos de aprendizaje

- **5.1** Explicar cómo funciona el bucle de eventos de asyncio.
- **5.2** Elegir entre `async def` y `def` en FastAPI sin bloquear el servidor.
- **5.3** Probar la API con `TestClient` y sustituir dependencias.

## El bucle de eventos

**asyncio** ejecuta **corrutinas** (`async def`) en **un solo hilo**. Cuando una corrutina espera con `await` (una respuesta de red, un temporizador), cede el control al **bucle de eventos**, que avanza otra. Así, un proceso atiende muchas esperas a la vez sin un hilo por petición.

La condición es que **nadie bloquee el hilo**. Una llamada bloqueante (`time.sleep`, `requests.get`, un controlador de base de datos síncrono) dentro de una corrutina detiene el bucle, y con él **todas** las peticiones.

## La prueba

Tres rutas que esperan un segundo, servidas con uvicorn, y 10 peticiones simultáneas a cada una con `httpx.AsyncClient` y `asyncio.gather`:

```python
@app.get("/async-bloqueante")
async def async_bloqueante() -> str:
    time.sleep(1)            # bloquea el bucle de eventos
    return "ok"

@app.get("/async-correcto")
async def async_correcto() -> str:
    await asyncio.sleep(1)   # cede el control mientras espera
    return "ok"

@app.get("/sync")
def sync() -> str:
    time.sleep(1)            # FastAPI lo ejecuta en un hilo aparte
    return "ok"
```

```text
10 peticiones a /async-bloqueante: 10.05 s
10 peticiones a /async-correcto: 1.01 s
10 peticiones a /sync: 1.01 s
```

- `async def` con una llamada bloqueante es **el peor caso**: las peticiones se atienden una detrás de otra.
- `async def` con `await` sobre una biblioteca asíncrona (`httpx.AsyncClient`, `asyncpg`, SQLAlchemy asíncrono) escala.
- `def` normal también funciona: FastAPI la ejecuta en un **grupo de hilos** externo para no bloquear el bucle.

```mermaid
flowchart LR
    P["<b>10 peticiones</b><br/>a la vez"]
    subgraph HILO["<b>Hilo del bucle de eventos</b>"]
        BL["<b>async def + time.sleep</b><br/>10,05 s"]
        OK["<b>async def + await</b><br/>1,01 s"]
    end
    subgraph POOL["<b>Grupo de hilos</b>"]
        SY["<b>def + time.sleep</b><br/>1,01 s"]
    end
    P --> BL
    P --> OK
    P --> SY
    class P actor
    class BL aviso
    class OK,SY proceso
    class BL foco
```

```nodos
P:
  titulo: La prueba
  texto: Tres rutas que esperan un segundo, y 10 peticiones simultáneas a cada una con httpx.AsyncClient.
HILO:
  concepto: bucle-eventos
BL:
  titulo: El peor caso
  texto: La llamada bloqueante detiene el bucle, y con él todas las peticiones, que se atienden una detrás de otra.
OK:
  concepto: corrutina
POOL:
  titulo: Grupo de hilos
  texto: FastAPI ejecuta las rutas declaradas con def en hilos aparte para no bloquear el bucle.
SY:
  titulo: def normal
  texto: La opción correcta si usas bibliotecas síncronas, como la sesión de SQLAlchemy del tema.
```

La regla práctica: usa `async def` **solo** si todo lo que espera dentro es asíncrono; si usas bibliotecas síncronas, declara la ruta con `def`. La aplicación del tema usa `def` porque su sesión de SQLAlchemy es síncrona.

## Pruebas

`TestClient` (requiere `httpx`) lanza peticiones a la aplicación sin servidor real, y **`app.dependency_overrides`** sustituye dependencias. Aquí, la base de datos de cada prueba es SQLite en memoria:

```python
@pytest.fixture
def cliente():
    fabrica = crear_fabrica("sqlite://")      # en memoria, con StaticPool

    def sesion_de_prueba():
        with fabrica() as s:
            yield s

    app.dependency_overrides[obtener_sesion] = sesion_de_prueba
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_404(cliente):
    r = cliente.get("/productos/99")
    assert r.status_code == 404
```

- La **fixture** de pytest prepara el cliente y, tras el `yield`, limpia. Cada prueba tiene su base de datos vacía.
- SQLite en memoria crea una base **por conexión**; con `StaticPool` todas las sesiones comparten una. Sin él, la primera versión de las pruebas falló con `OperationalError`: la tabla no existía en la conexión de la petición.
- Las 3 pruebas pasaron, y `ruff` y `mypy` no encontraron errores.

SQLite sirve para pruebas rápidas, pero no se comporta igual que PostgreSQL. Para probar consultas o transacciones de verdad, usa la misma base que en producción con Testcontainers (tema de pruebas).

## Puntos clave

- asyncio atiende muchas esperas en un hilo, siempre que nadie bloquee el bucle.
- `async def` con `time.sleep` serializó 10 peticiones (10,05 s); con `await asyncio.sleep` o con `def`, 1,01 s.
- Usa `async def` solo con bibliotecas asíncronas; con síncronas, `def`.
- `TestClient` y `dependency_overrides` prueban la API con dependencias sustituidas.
- SQLite en memoria necesita `StaticPool`, y no sustituye a la base de producción en pruebas de integración.

## Referencias

- Python, [asyncio](https://docs.python.org/3/library/asyncio.html) y [Coroutines and tasks](https://docs.python.org/3/library/asyncio-task.html).
- FastAPI, [Concurrency and async / await](https://fastapi.tiangolo.com/async/).
- FastAPI, [Testing](https://fastapi.tiangolo.com/tutorial/testing/) y [Testing dependencies with overrides](https://fastapi.tiangolo.com/advanced/testing-dependencies/).
- pytest, [How to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html).
