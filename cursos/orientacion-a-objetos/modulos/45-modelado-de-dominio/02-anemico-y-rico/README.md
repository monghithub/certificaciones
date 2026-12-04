# Modelo anémico y modelo rico

## Objetivos de aprendizaje

- **4.5.2** Distinguir el modelo anémico del modelo rico.

## Dos formas de repartir las reglas

**Modelo anémico** (en Java): el pedido es una bolsa de datos y las reglas viven en un servicio.

```java
class Pedido {
    private List<Linea> lineas;
    private String estado;
    public List<Linea> getLineas() { return lineas; }
    public void setEstado(String estado) { this.estado = estado; }
    // ...getters y setters de todo
}

class ServicioPedidos {
    void anadir(Pedido p, Linea l) {
        if (!p.getEstado().equals("ABIERTO")) throw new IllegalStateException();
        p.getLineas().add(l);            // nada impide hacer esto desde cualquier otro sitio
    }
}
```

**Modelo rico** (en Python, el de la práctica): el pedido tiene los datos y las reglas que los protegen.

```python
class Pedido:
    def anadir(self, articulo: str, unidades: int, precio: Dinero) -> None:
        if self._estado is not Estado.ABIERTO:
            raise RuntimeError(f"el pedido {self._id} ya está confirmado")
        ...                              # nadie puede añadir líneas sin pasar por aquí

    def confirmar(self) -> None:
        if not self._lineas:
            raise RuntimeError("no se puede confirmar un pedido vacío")
        self._estado = Estado.CONFIRMADO
```

| | Modelo anémico | Modelo rico |
|---|---|---|
| Clases del dominio | Solo datos, con getters y setters | Datos y comportamiento |
| Reglas | En servicios aparte | En la entidad o el agregado que tiene los datos |
| ¿Se pueden saltar las reglas? | Sí: basta con usar los setters | No: los cambios pasan por métodos que validan |
| Síntomas | Servicios largos con `get` y `set` encadenados; reglas repetidas | Métodos con nombres de negocio (`confirmar`, `anadir`) |

Es la orientación a objetos del nivel 1 llevada al dominio: **datos y reglas juntos**, y «pide, no preguntes».

## ¿Hay sitio para los servicios?

Sí, para lo que **no pertenece a ningún objeto**: coordinar varios agregados, hablar con sistemas externos, transacciones. Un **servicio de aplicación** carga el pedido, le pide `confirmar()` y lo guarda; la regla de confirmación sigue en el pedido.

## Cuándo el anémico no es un problema

En aplicaciones que solo guardan y muestran datos (CRUD) sin reglas de negocio, un modelo de datos simple basta. El modelo rico paga cuando hay **reglas que proteger**.

## Puntos clave

- Modelo anémico: clases con solo datos y reglas en servicios; cualquiera puede saltárselas.
- Modelo rico: cada entidad o agregado tiene los datos y las reglas que los protegen.
- Los servicios coordinan agregados y hablan con el exterior, pero no contienen las reglas del dominio.
- Para aplicaciones sin reglas (CRUD), un modelo de datos simple basta.

## Referencias

- En «Informática Básica»: [Eventos, servicios y repositorios](/c/informatica-basica/modulo/13-domain-driven-design/04-eventos-servicios-y-repositorios).
- dev.java, [Object-Oriented Programming Concepts](https://dev.java/learn/language/oop/classes/).
