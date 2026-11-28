# APIs con FastAPI

## Objetivos de aprendizaje

- **4.1** Declarar rutas cuyos parámetros y respuestas se validan por sus tipos.
- **4.2** Inyectar una sesión de base de datos con dependencias.
- **4.3** Devolver errores y conocer la respuesta 422.
- **4.4** Persistir con SQLAlchemy 2.

## Rutas

```python
app = FastAPI(title="Tienda")

SesionDep = Annotated[Session, Depends(obtener_sesion)]

@app.post("/productos", status_code=status.HTTP_201_CREATED)
def crear(nuevo: NuevoProducto, sesion: SesionDep) -> ProductoLeido:
    producto = Producto(nombre=nuevo.nombre, precio=nuevo.precio)
    sesion.add(producto)
    sesion.commit()
    return ProductoLeido.model_validate(producto)

@app.get("/productos/{producto_id}")
def leer(producto_id: int, sesion: SesionDep) -> ProductoLeido:
    producto = sesion.get(Producto, producto_id)
    if producto is None:
        raise HTTPException(status_code=404, detail=f"No existe el producto {producto_id}")
    return ProductoLeido.model_validate(producto)
```

FastAPI lee las **anotaciones**:

- Un parámetro de tipo `BaseModel` (`nuevo`) es el **cuerpo** JSON, validado con Pydantic.
- Un parámetro que aparece en la ruta (`producto_id: int`) se toma de ella y se convierte a `int`.
- Un parámetro simple que no está en la ruta (`menos_de: float = 30`) es un parámetro de consulta (`?menos_de=30`).
- El tipo de **retorno** filtra y documenta la respuesta.

Con todo eso genera la documentación **OpenAPI**, navegable en `/docs`.

## Errores

- Si la entrada no valida, FastAPI responde **422** (*Unprocessable Content*) con la lista de errores de Pydantic, sin ejecutar la función.
- Los errores propios se lanzan con `HTTPException`. En la prueba, `GET /productos/99` devolvió `404` con `{"detail": "No existe el producto 99"}`.

FastAPI usa **422** para la validación, y no el 400 de Spring: conviene saberlo al escribir clientes y pruebas.

## Dependencias

Una **dependencia** es una función que FastAPI ejecuta antes de la ruta para obtener algo que necesita. La sesión de base de datos es el caso típico:

```python
def obtener_sesion() -> Iterator[Session]:
    with fabrica() as sesion:
        yield sesion
```

Con `yield`, el código posterior se ejecuta **cuando la ruta ha terminado**: aquí, el `with` cierra la sesión siempre, haya error o no. Las dependencias se pueden encadenar (el usuario actual depende del token, que depende de la cabecera) y, sobre todo, **sustituir en pruebas** (lección siguiente).

```mermaid
sequenceDiagram
    participant CLI as Cliente HTTP
    participant FA as FastAPI
    participant DEP as obtener_sesion
    participant RUTA as Ruta
    CLI->>FA: GET /productos/1
    FA->>DEP: ejecuta la dependencia
    DEP-->>FA: yield sesión
    FA->>RUTA: llama con la sesión inyectada
    RUTA-->>FA: respuesta
    FA->>DEP: continúa tras el yield
    Note over DEP: el with cierra la sesión, haya error o no
    FA-->>CLI: respuesta JSON
```

```nodos
CLI:
  titulo: Cliente HTTP
  texto: Un navegador, otro servicio o el cliente de pruebas.
FA:
  concepto: fastapi
DEP:
  concepto: dependencia-fastapi
RUTA:
  titulo: La ruta
  texto: Recibe la sesión como parámetro y no sabe de dónde sale. En las pruebas se sustituye la dependencia por otra.
```

## SQLAlchemy 2

```python
class Producto(Base):
    __tablename__ = "productos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    precio: Mapped[Decimal] = mapped_column(Numeric(10, 2))
```

El estilo de SQLAlchemy 2 declara las columnas con `Mapped[...]`, que mypy entiende. Las consultas se escriben con `select`:

```python
sesion.scalars(select(Producto).where(Producto.precio < menos_de).order_by(Producto.precio))
```

## Puntos clave

- FastAPI deduce de las anotaciones el cuerpo, la ruta, la consulta y la respuesta, y genera OpenAPI en `/docs`.
- La validación fallida da 422 sin ejecutar la función; `HTTPException` devuelve los errores propios.
- Las dependencias con `yield` abren y cierran recursos por petición.
- SQLAlchemy 2 usa `Mapped[...]` y `select(...)`, compatibles con mypy.

## Referencias

- FastAPI, [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/) y [Dependencies with yield](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/).
- FastAPI, [Handling errors](https://fastapi.tiangolo.com/tutorial/handling-errors/).
- SQLAlchemy, [ORM Quick Start](https://docs.sqlalchemy.org/en/21/orm/quickstart.html).
