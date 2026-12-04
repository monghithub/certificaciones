# Herencia frágil

## Objetivos de aprendizaje

- **3.1.1** Reconocer la fragilidad de heredar de clases que no controlas.

## Un ejemplo que parece correcto

Una agenda quiere guardar los nombres en minúsculas para que «Ana» y «ANA» sean la misma entrada. Como una agenda «es un» mapa de nombres a teléfonos, se hereda del mapa de la biblioteca estándar y se sobrescribe el método que inserta:

```java pestaña
class AgendaHeredada extends HashMap<String, String> {
    @Override
    public String put(String nombre, String telefono) {
        return super.put(nombre.toLowerCase(), telefono);
    }
}

heredada.put("Ana", "600111222");
heredada.putAll(Map.of("LUIS", "600333444"));
// {LUIS=600333444, ana=600111222}
```

```python pestaña
class AgendaHeredada(dict):
    def __setitem__(self, nombre: str, telefono: str) -> None:
        super().__setitem__(nombre.lower(), telefono)

heredada["Ana"] = "600111222"
heredada.update({"LUIS": "600333444"})
# {'LUIS': '600333444', 'ana': '600111222'}
```

«LUIS» se ha guardado en mayúsculas. La inserción masiva (`putAll` en Java, `update` en Python) **no pasa** por el método sobrescrito: la implementación de `HashMap` y de `dict` inserta por su cuenta. Es la salida real de la práctica con Java 25 y Python 3.15.

## Por qué ocurre

Al heredar, la subclase depende de **cómo está hecha por dentro** la superclase, no solo de qué hace:

- Qué métodos llaman a qué otros métodos (aquí, que `putAll` no llama a `put`).
- Esos detalles no están en el contrato y pueden cambiar entre versiones.
- La subclase hereda **todos** los métodos públicos, también los que se saltan su regla (`putIfAbsent`, `merge`, `compute`…).

A esto se le llama **herencia frágil**: la subclase se rompe por detalles de la superclase que no controla ni ve.

```mermaid
flowchart TB
    subgraph H["🧬 <b>AgendaHeredada</b>"]
        P["✏️ <b>put</b><br/>sobrescrito: minúsculas"]
        PA["📥 <b>putAll, merge, compute…</b><br/>heredados tal cual"]
    end
    PA -.->|"no llaman a put"| M["🗃️ <b>HashMap por dentro</b><br/>inserta directamente"]
    P --> M
    class P accion
    class PA aviso
    class M dato
```

```nodos
H:
  concepto: herencia-fragil
P:
  concepto: sobrescritura
  texto: Solo esta vía de inserción aplica la regla de las minúsculas.
PA:
  titulo: Métodos heredados
  texto: La subclase los hereda todos, también los que se saltan la regla. Habría que sobrescribirlos uno a uno y vigilar las versiones nuevas.
M:
  titulo: Implementación de la superclase
  texto: Cómo inserta HashMap por dentro no forma parte de su contrato y puede cambiar.
```

## Señales de alarma

- Heredar de clases de la biblioteca estándar o de terceros (`HashMap`, `ArrayList`, `dict`, `list`) para añadir una regla.
- Sobrescribir un método y tener que «acordarte» de sobrescribir otros relacionados.
- Que la subclase solo use una parte pequeña de la superclase.

Python ofrece `collections.UserDict` y `UserList` precisamente para heredar sin este problema: sus métodos masivos sí pasan por `__setitem__`. Aun así, la composición suele ser más clara.

## Puntos clave

- Heredar ata la subclase a cómo está hecha por dentro la superclase.
- Los métodos masivos (`putAll`, `update`) de `HashMap` y `dict` no pasan por el método de inserción sobrescrito.
- La subclase hereda todos los métodos públicos, incluidos los que se saltan su regla.
- Heredar de clases que no controlas para añadir una regla es una señal de alarma.
- En Python, `UserDict` y `UserList` están pensadas para heredar; la composición suele ser más clara.

## Referencias

- dev.java, [Inheritance](https://dev.java/learn/language/oop/inheritance/).
- Oracle, [`HashMap`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html) (Java 25).
- Documentación de Python, [`collections.UserDict`](https://docs.python.org/3/library/collections.html#collections.UserDict).
