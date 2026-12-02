# Descriptores y metaclases

## Objetivos de aprendizaje

- **4.4.2** Usar descriptores y metaclases de Python.

## Descriptores

Un **descriptor** es un objeto con `__get__`, `__set__` o `__delete__` que, puesto como **atributo de clase**, controla el acceso a ese atributo en todas las instancias. `property`, `classmethod` y `staticmethod` están hechos con descriptores.

```python
class Positivo:
    def __set_name__(self, propietario: type, nombre: str) -> None:
        self._nombre = "_" + nombre                  # Python le dice cómo se llama

    def __get__(self, obj, tipo=None) -> int:
        return getattr(obj, self._nombre)

    def __set__(self, obj, valor: int) -> None:
        if valor <= 0:
            raise ValueError(f"{self._nombre[1:]} debe ser positivo: {valor}")
        setattr(obj, self._nombre, valor)


class Producto:
    precio = Positivo()                              # una regla, varios atributos
    stock = Positivo()
```

Frente a `property`, un descriptor se **reutiliza**: la misma regla para `precio`, `stock` y cualquier otra clase.

## Intervenir al crear una clase

Las clases de Python también son objetos, creados por una **metaclase** (`type` por defecto: `type(int)` es `type`). Hay tres herramientas, de la más sencilla a la más potente:

| Herramienta | Qué permite | Ejemplo |
|---|---|---|
| **`__init_subclass__`** | Que una clase se entere de cada subclase al definirse | Registrar exportadores por formato |
| **Decorador de clase** | Recibir la clase recién creada y modificarla o envolverla | `@dataclass` |
| **Metaclase** | Controlar cómo se construye la propia clase | Marcos de modelos de datos |

```python
class Exportador:
    registro: dict[str, type["Exportador"]] = {}

    def __init_subclass__(cls, formato: str, **kwargs) -> None:
        super().__init_subclass__(**kwargs)
        Exportador.registro[formato] = cls


class ExportadorCsv(Exportador, formato="csv"):
    pass

# sorted(Exportador.registro) → ['csv', 'json']
```

Lo mismo con una metaclase sería más largo:

```python
class Registro(type):
    clases: list[str] = []

    def __new__(mcs, nombre, bases, ns):
        cls = super().__new__(mcs, nombre, bases, ns)
        Registro.clases.append(nombre)
        return cls

class Modelo(metaclass=Registro): ...
class Cliente(Modelo): ...
# Registro.clases → ['Modelo', 'Cliente'];  type(Cliente) → Registro
```

Regla práctica: si `__init_subclass__` o un decorador de clase bastan, **no uses metaclases**. Combinar dos clases con metaclases distintas da conflictos difíciles de resolver.

## Puntos clave

- Un descriptor controla el acceso a un atributo desde la clase; `property` es un descriptor.
- `__set_name__` le dice al descriptor el nombre del atributo en que se ha puesto.
- Las clases son objetos creados por una metaclase, `type` por defecto.
- Para reaccionar a subclases, `__init_subclass__`; para modificar una clase, un decorador de clase; las metaclases, solo si nada más basta.

## Referencias

- Documentación de Python, [Descriptor HowTo Guide](https://docs.python.org/3/howto/descriptor.html), [Metaclasses](https://docs.python.org/3/reference/datamodel.html#metaclasses) y [`__init_subclass__`](https://docs.python.org/3/reference/datamodel.html#object.__init_subclass__).
