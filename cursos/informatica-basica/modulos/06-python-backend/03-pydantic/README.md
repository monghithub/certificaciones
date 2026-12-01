# Validación con Pydantic

## Objetivos de aprendizaje

- **3.1** Declarar modelos de entrada y salida con restricciones.
- **3.2** Escribir validadores propios.
- **3.3** Cargar la configuración desde el entorno con pydantic-settings.
- **3.4** Saber cómo se serializan los datos a JSON.

## Modelos

**Pydantic** usa las anotaciones de tipo para **convertir y validar** la entrada. Al contrario que Python solo, aquí los tipos sí se aplican al ejecutar:

```python
class NuevoProducto(BaseModel):
    nombre: Annotated[str, Field(min_length=1, max_length=80)]
    precio: Annotated[Decimal, Field(gt=0, decimal_places=2)]
    etiquetas: list[str] = []

    @field_validator("nombre")
    @classmethod
    def sin_espacios_sobrantes(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("el nombre no puede estar vacío")
        return v
```

- `Field` añade restricciones: longitud, mínimos y máximos, decimales.
- Un **validador** (`@field_validator`) aplica reglas propias y puede **transformar** el valor: aquí quita los espacios sobrantes, así que `"  libro "` se guarda como `"libro"`.
- Pydantic **convierte** cuando tiene sentido: el texto `"20"` pasa a `Decimal("20")`. Si no puede, da un error.

Con `{"nombre": "   ", "precio": -1}`, Pydantic devolvió **todos** los errores a la vez, cada uno con su ubicación:

```text
[{'type': 'value_error', 'loc': ['body', 'nombre'], 'msg': 'Value error, el nombre no puede estar vacío', ...},
 {'type': 'greater_than', 'loc': ['body', 'precio'], 'msg': 'Input should be greater than 0', ...}]
```

## Modelos de salida

El modelo de salida se separa del de entrada y de la tabla:

```python
class ProductoLeido(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    precio: Decimal
```

`from_attributes=True` permite crearlo desde un objeto de SQLAlchemy con `ProductoLeido.model_validate(producto)`. Solo los campos declarados salen en la respuesta.

## Serialización

Al convertir a JSON, Pydantic serializó el `Decimal` como **cadena**: la respuesta fue `{"id": 1, "nombre": "libro", "precio": "20"}`. Así no se pierde precisión, porque un número JSON se lee normalmente como coma flotante. El cliente debe saberlo, y la documentación OpenAPI lo refleja.

## Configuración con pydantic-settings

```python
class Ajustes(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TIENDA_", env_file=".env")

    url_bd: str = "sqlite:///./tienda.db"
    envio_gratis_desde: Decimal = Field(default=Decimal("50"), ge=0)
```

`Ajustes()` lee `TIENDA_URL_BD` y `TIENDA_ENVIO_GRATIS_DESDE` del entorno (o de `.env`), con los mismos tipos y validaciones que un modelo. Un valor inválido falla al arrancar, no en la primera petición. Es el equivalente de `@ConfigurationProperties` en Spring.

## Puntos clave

- Pydantic aplica los tipos al ejecutar: convierte y valida.
- `Field` declara restricciones; `@field_validator` añade reglas y transformaciones.
- Devuelve todos los errores juntos, con su ubicación.
- Modelos de entrada y salida separados; `from_attributes` crea la salida desde el ORM.
- `Decimal` se serializa como cadena para no perder precisión.
- `BaseSettings` carga y valida la configuración desde el entorno.

## Referencias

- Pydantic, [Models](https://docs.pydantic.dev/latest/concepts/models/) y [Validators](https://docs.pydantic.dev/latest/concepts/validators/).
- Pydantic, [Serialization](https://docs.pydantic.dev/latest/concepts/serialization/).
- Pydantic, [Settings management](https://docs.pydantic.dev/latest/concepts/pydantic_settings/).
