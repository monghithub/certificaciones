# Práctica: un exportador por reflexión y atributos con reglas

## Objetivos de aprendizaje

- **4.4.1** Exportar un objeto a CSV leyendo sus campos por reflexión.
- **4.4.2** Validar atributos con un descriptor y registrar subclases con `__init_subclass__`.
- **4.4.3** Usar una anotación propia como metadato.

## Qué vas a hacer

En Java, un exportador que no conoce la clase `Cliente`: busca los campos con `@Columna` y los lee. En Python, un descriptor `Positivo` que valida precio y stock, y un registro automático de exportadores.

## El código

[//]: # (practica:44-metaprogramacion)

```java pestaña
import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

// Anotación propia, disponible al ejecutar para leerla con reflexión
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.FIELD)
@interface Columna {
    String nombre();
}

class Cliente {
    @Columna(nombre = "nombre_completo")
    private final String nombre;
    @Columna(nombre = "ciudad")
    private final String ciudad;
    private final String notasInternas; // sin anotación: no se exporta

    Cliente(String nombre, String ciudad, String notas) {
        this.nombre = nombre;
        this.ciudad = ciudad;
        this.notasInternas = notas;
    }

    public String saludo() {
        return "Hola, " + nombre;
    }
}

public class Main {
    // Exportador genérico: no conoce Cliente, lo inspecciona al ejecutar
    static String aCsv(Object objeto) throws IllegalAccessException {
        List<String> partes = new ArrayList<>();
        Field[] campos = objeto.getClass().getDeclaredFields();
        // La especificación no garantiza el orden de getDeclaredFields: se ordena para una salida estable
        Arrays.sort(campos, Comparator.comparing(Field::getName));
        for (Field campo : campos) {
            Columna c = campo.getAnnotation(Columna.class);
            if (c != null) {
                campo.setAccessible(true); // salta el private: la reflexión rompe la encapsulación
                partes.add(c.nombre() + "=" + campo.get(objeto));
            }
        }
        return String.join(";", partes);
    }

    public static void main(String[] args) throws Exception {
        Cliente ana = new Cliente("Ana Pérez", "Zaragoza", "no llamar los lunes");
        System.out.println(aCsv(ana));
        Method m = Cliente.class.getMethod("saludo"); // llamar a un método por su nombre
        System.out.println(m.invoke(ana));
    }
}
```

```python pestaña
from typing import Any


# Descriptor: controla el acceso a un atributo desde la clase que lo usa
class Positivo:
    def __set_name__(self, propietario: type, nombre: str) -> None:
        self._nombre = "_" + nombre

    def __get__(self, obj: Any, tipo: type | None = None) -> int:
        return getattr(obj, self._nombre)

    def __set__(self, obj: Any, valor: int) -> None:
        if valor <= 0:
            raise ValueError(f"{self._nombre[1:]} debe ser positivo: {valor}")
        setattr(obj, self._nombre, valor)


# __init_subclass__: la superclase se entera de cada subclase al definirse
class Exportador:
    registro: dict[str, type["Exportador"]] = {}

    def __init_subclass__(cls, formato: str, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        Exportador.registro[formato] = cls


class ExportadorCsv(Exportador, formato="csv"):
    pass


class ExportadorJson(Exportador, formato="json"):
    pass


class Producto:
    precio = Positivo()  # un mismo descriptor sirve para muchos atributos
    stock = Positivo()

    def __init__(self, precio: int, stock: int) -> None:
        self.precio = precio
        self.stock = stock


taza = Producto(450, 10)
print("Precio:", taza.precio, "stock:", taza.stock)
try:
    taza.stock = 0
except ValueError as e:
    print("Rechazado:", e)
print("Formatos:", sorted(Exportador.registro))
print("Atributos de la clase:", [n for n in vars(Producto) if not n.startswith("__")])
print("Llamada por nombre:", getattr(taza, "precio"))
```

Salida:

```java pestaña
ciudad=Zaragoza;nombre_completo=Ana Pérez
Hola, Ana Pérez
```

```python pestaña
Precio: 450 stock: 10
Rechazado: stock debe ser positivo: 0
Formatos: ['csv', 'json']
Atributos de la clase: ['precio', 'stock']
Llamada por nombre: 450
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **`notasInternas` no se exporta:** no lleva `@Columna`. El metadato decide, no el código del exportador.
2. **El exportador lee campos `private`:** la reflexión salta la encapsulación con `setAccessible(true)`.
3. **En Python, `vars(Producto)` muestra `precio` y `stock`** como atributos de clase: son los descriptores. Los valores reales están en `_precio` y `_stock` de cada instancia.

## Ejercicios

1. Quita `@Retention(RetentionPolicy.RUNTIME)` y vuelve a ejecutar. ¿Por qué el CSV sale vacío?
2. Añade un descriptor `NoVacio` para textos y úsalo en un nombre de producto.
3. Intenta definir `class ExportadorXml(Exportador)` sin `formato`. Lee el error.

### Preguntas de reflexión

- **¿Qué pasa si alguien renombra el campo `nombre` de `Cliente`?** El CSV sigue funcionando, porque usa el nombre de la anotación; pero `getMethod("saludo")` fallaría al ejecutar si se renombrara el método.
- **¿Por qué el descriptor guarda el valor en `_precio` y no en `precio`?** Porque `precio` es el propio descriptor en la clase; escribir ahí lo sustituiría.
