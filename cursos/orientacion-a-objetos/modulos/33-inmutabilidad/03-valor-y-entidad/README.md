# Objetos de valor y entidades

## Objetivos de aprendizaje

- **3.3.3** Distinguir objetos de valor y entidades.

## Dos tipos de objeto

| | Objeto de valor | Entidad |
|---|---|---|
| Se define por | Sus valores | Su identidad, que se mantiene aunque cambien sus datos |
| Ejemplos | Dinero, fecha, dirección, color, rango de fechas | Cliente, pedido, cuenta, reserva |
| Igualdad | Por valor: dos billetes de 5 € son intercambiables | Por identificador: dos clientes llamados Ana son personas distintas |
| ¿Cambia? | No: se sustituye por otro | Sí, mediante métodos que validan |
| En código | `record`, `dataclass(frozen=True)` | Clase normal con identificador y métodos |

```java pestaña
record Direccion(String calle, String ciudad) {}        // valor

class Cliente {                                         // entidad
    private final String id;
    private Direccion direccion;

    void mudarseA(Direccion nueva) {                    // cambia sustituyendo el valor
        this.direccion = nueva;
    }

    @Override
    public boolean equals(Object o) {                   // igualdad por identificador
        return o instanceof Cliente c && id.equals(c.id);
    }

    @Override
    public int hashCode() {
        return id.hashCode();
    }
}
```

```python pestaña
@dataclass(frozen=True)
class Direccion:                                        # valor
    calle: str
    ciudad: str


class Cliente:                                          # entidad
    def __init__(self, id_: str, direccion: Direccion) -> None:
        self._id = id_
        self._direccion = direccion

    def mudarse_a(self, nueva: Direccion) -> None:      # cambia sustituyendo el valor
        self._direccion = nueva

    def __eq__(self, otro: object) -> bool:             # igualdad por identificador
        return isinstance(otro, Cliente) and self._id == otro._id

    def __hash__(self) -> int:
        return hash(self._id)
```

## Por qué separarlos

- **Los valores llevan reglas pequeñas y reutilizables:** `Dinero` sabe sumar sin mezclar monedas; un `RangoDeFechas` sabe si se solapa con otro. Las entidades las usan en lugar de repetirlas.
- **Menos errores de estado compartido:** como los valores son inmutables, se pasan de una entidad a otra sin miedo.
- **Mejor vocabulario:** `Dinero` y `Email` dicen más que `int` y `String`. Usar tipos primitivos para todo se conoce como obsesión por los primitivos.

```mermaid
flowchart LR
    C["🧑 <b>Cliente</b><br/>entidad: id C-17"] -->|"tiene"| D["🏠 <b>Direccion</b><br/>valor inmutable"]
    C -->|"tiene"| E["📧 <b>Email</b><br/>valor inmutable"]
    P["🧾 <b>Pedido</b><br/>entidad: id P-903"] -->|"total"| M["💶 <b>Dinero</b><br/>valor inmutable"]
    class C,P proceso
    class D,E,M dato
```

```nodos
C:
  concepto: entidad
  texto: Se identifica por su id. Puede mudarse o cambiar de correo y sigue siendo el mismo cliente.
D:
  concepto: objeto-de-valor
  texto: Si el cliente se muda, se sustituye la dirección entera por otra.
E:
  concepto: objeto-de-valor
  texto: Un tipo propio para el correo puede validar el formato al construirse.
P:
  concepto: entidad
  texto: Tiene ciclo de vida (creado, pagado, enviado) e identidad propia.
M:
  concepto: objeto-de-valor
  texto: Dos importes iguales son intercambiables.
```

Esta distinción es central en el diseño guiado por el dominio (DDD), que se trata en el nivel Experto y en el tema [Domain-Driven Design](/c/informatica-basica/modulo/13-domain-driven-design/03-agregados) de «Informática Básica».

## Puntos clave

- Un objeto de valor se define por sus valores; una entidad, por su identidad.
- Los valores se comparan por valor y son inmutables; las entidades se comparan por identificador y cambian mediante métodos.
- Una entidad cambia un valor sustituyéndolo por otro.
- Tipos de valor propios (`Dinero`, `Email`) concentran reglas y mejoran el vocabulario frente a los primitivos.
- La distinción es la base del modelado de dominio.

## Referencias

- dev.java, [Using Record to Model Immutable Data](https://dev.java/learn/language/oop/records/).
- Documentación de Python, [`dataclasses`](https://docs.python.org/3/library/dataclasses.html).
