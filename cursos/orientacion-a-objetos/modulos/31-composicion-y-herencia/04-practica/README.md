# Práctica: la agenda heredada y la compuesta

## Objetivos de aprendizaje

- **3.1.1** Provocar el fallo de la herencia frágil.
- **3.1.2** Corregirlo con composición y delegación.

## Qué vas a hacer

Dos agendas que guardan los nombres en minúsculas. La primera hereda de `HashMap`/`dict` y falla con la inserción masiva; la segunda compone un mapa privado y aplica la regla siempre.

## El código

[//]: # (practica:31-composicion)

```java pestaña
import java.util.HashMap;
import java.util.Map;
import java.util.TreeMap;

// Herencia: la agenda ES un HashMap y quiere guardar los nombres en minúsculas
class AgendaHeredada extends HashMap<String, String> {
    @Override
    public String put(String nombre, String telefono) {
        return super.put(nombre.toLowerCase(), telefono);
    }
}

// Composición: la agenda TIENE un mapa y decide qué ofrece
class Agenda {
    private final Map<String, String> telefonos = new HashMap<>();

    void guardar(String nombre, String telefono) {
        telefonos.put(nombre.toLowerCase(), telefono);
    }

    void guardarTodos(Map<String, String> otros) {
        otros.forEach(this::guardar); // reutiliza la regla
    }

    String buscar(String nombre) {
        return telefonos.get(nombre.toLowerCase());
    }

    Map<String, String> ordenada() {
        return new TreeMap<>(telefonos);
    }
}

public class Main {
    public static void main(String[] args) {
        AgendaHeredada heredada = new AgendaHeredada();
        heredada.put("Ana", "600111222");
        heredada.putAll(Map.of("LUIS", "600333444")); // putAll no pasa por put
        System.out.println("Heredada: " + new TreeMap<>(heredada));

        Agenda agenda = new Agenda();
        agenda.guardar("Ana", "600111222");
        agenda.guardarTodos(Map.of("LUIS", "600333444"));
        System.out.println("Compuesta: " + agenda.ordenada());
        System.out.println("Buscar Luis: " + agenda.buscar("Luis"));
    }
}
```

```python pestaña
# Herencia: la agenda ES un dict y quiere guardar los nombres en minúsculas
class AgendaHeredada(dict):
    def __setitem__(self, nombre: str, telefono: str) -> None:
        super().__setitem__(nombre.lower(), telefono)


# Composición: la agenda TIENE un diccionario y decide qué ofrece
class Agenda:
    def __init__(self) -> None:
        self._telefonos: dict[str, str] = {}

    def guardar(self, nombre: str, telefono: str) -> None:
        self._telefonos[nombre.lower()] = telefono

    def guardar_todos(self, otros: dict[str, str]) -> None:
        for nombre, telefono in otros.items():
            self.guardar(nombre, telefono)  # reutiliza la regla

    def buscar(self, nombre: str) -> str | None:
        return self._telefonos.get(nombre.lower())

    def ordenada(self) -> dict[str, str]:
        return dict(sorted(self._telefonos.items()))


heredada = AgendaHeredada()
heredada["Ana"] = "600111222"
heredada.update({"LUIS": "600333444"})  # update no pasa por __setitem__
print("Heredada:", dict(sorted(heredada.items())))

agenda = Agenda()
agenda.guardar("Ana", "600111222")
agenda.guardar_todos({"LUIS": "600333444"})
print("Compuesta:", agenda.ordenada())
print("Buscar Luis:", agenda.buscar("Luis"))
```

Salida:

```java pestaña
Heredada: {LUIS=600333444, ana=600111222}
Compuesta: {ana=600111222, luis=600333444}
Buscar Luis: 600333444
```

```python pestaña
Heredada: {'LUIS': '600333444', 'ana': '600111222'}
Compuesta: {'ana': '600111222', 'luis': '600333444'}
Buscar Luis: 600333444
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **«LUIS» queda en mayúsculas en la heredada:** la inserción masiva no pasa por el método sobrescrito, en ninguno de los dos lenguajes.
2. **La compuesta guarda «luis»:** `guardarTodos` reutiliza `guardar`, así que la regla se aplica siempre.
3. **La compuesta ofrece tres operaciones**, no todas las de un mapa. Nadie puede llamar a `merge` o `setdefault` para saltarse la regla.

## Ejercicios

1. En la heredada, prueba `putIfAbsent("MARTA", ...)` en Java y `setdefault("MARTA", ...)` en Python. ¿Aplican la regla?
2. Cambia en Python `AgendaHeredada(dict)` por `AgendaHeredada(UserDict)` (de `collections`) y vuelve a ejecutar. ¿Qué cambia?
3. Añade a la agenda compuesta un método `borrar(nombre)` que también ignore mayúsculas.

### Preguntas de reflexión

- **¿Por qué no basta con sobrescribir también `putAll`?** Porque habría que sobrescribir todos los métodos que insertan, y vigilar los que añadan versiones futuras de la biblioteca.
- **¿Qué pierde la agenda compuesta?** No se puede pasar donde se espera un `Map`. Si hace falta, puede ofrecer una vista de solo lectura.
