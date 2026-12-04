# Delegación

## Objetivos de aprendizaje

- **3.1.2** Reutilizar comportamiento por delegación.

## Tener en lugar de ser

En lugar de **ser** un mapa, la agenda **tiene** un mapa privado y le **delega** el trabajo. Decide qué operaciones ofrece y todas pasan por su regla:

```java pestaña
class Agenda {
    private final Map<String, String> telefonos = new HashMap<>();

    void guardar(String nombre, String telefono) {
        telefonos.put(nombre.toLowerCase(), telefono);   // delega en el mapa
    }

    void guardarTodos(Map<String, String> otros) {
        otros.forEach(this::guardar);                    // reutiliza su propia regla
    }

    String buscar(String nombre) {
        return telefonos.get(nombre.toLowerCase());
    }
}
```

```python pestaña
class Agenda:
    def __init__(self) -> None:
        self._telefonos: dict[str, str] = {}

    def guardar(self, nombre: str, telefono: str) -> None:
        self._telefonos[nombre.lower()] = telefono     # delega en el diccionario

    def guardar_todos(self, otros: dict[str, str]) -> None:
        for nombre, telefono in otros.items():
            self.guardar(nombre, telefono)             # reutiliza su propia regla

    def buscar(self, nombre: str) -> str | None:
        return self._telefonos.get(nombre.lower())
```

## Qué se gana

| | Herencia de `HashMap`/`dict` | Composición con delegación |
|---|---|---|
| Operaciones que ofrece | Todas las del mapa (decenas) | Solo las que decide la agenda |
| ¿Puede alguien saltarse la regla? | Sí, por los métodos heredados | No: todo pasa por `guardar` |
| Si cambia la implementación del mapa | Puede romperse | No le afecta: solo usa el contrato |
| Cambiar el mapa por otra estructura | Imposible sin cambiar la jerarquía | Cambia un atributo privado |
| Coste | Ninguno | Escribir los métodos que se ofrecen |

## Delegar también entre objetos propios

La delegación no es solo para envolver colecciones. El avisador del nivel Básico delega el envío en sus canales; un pedido delega en sus líneas el cálculo del importe. Es la forma natural de colaborar entre objetos: cada uno hace lo suyo y pide al resto lo demás.

## Puntos clave

- Delegar es guardar un objeto y pasarle el trabajo, en lugar de heredar de su clase.
- La clase compuesta decide qué operaciones ofrece y todas pasan por sus reglas.
- No depende de cómo está hecho por dentro el objeto en que delega, solo de su contrato.
- Su coste es escribir los métodos que se ofrecen, que suelen ser pocos.

## Referencias

- dev.java, [Inheritance](https://dev.java/learn/language/oop/inheritance/).
- Documentación de Python, [Classes](https://docs.python.org/3/tutorial/classes.html).
