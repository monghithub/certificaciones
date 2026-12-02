# Igualdad y hash

## Objetivos de aprendizaje

- **2.6.1** Redefinir la igualdad respetando su contrato con el hash.

## Identidad e igualdad de valor

Dos billetes de 5 € son objetos distintos (identidad) pero valen lo mismo (igualdad de valor). Por defecto, Java y Python solo saben comparar identidades. Para comparar valores, la clase redefine la igualdad:

| | Identidad | Igualdad de valor | Por defecto, la igualdad de valor… |
|---|---|---|---|
| Java | `a == b` | `a.equals(b)` | … compara identidades (`Object.equals`) |
| Python | `a is b` | `a == b` (llama a `__eq__`) | … compara identidades (`object.__eq__`) |

## El contrato con el hash

Las tablas hash (`HashSet`, `HashMap`, `set`, `dict`) buscan primero por el **hash** y después comparan con la igualdad. Por eso hay un contrato:

> Si dos objetos son iguales, **deben** tener el mismo hash.

Si se redefine la igualdad y no el hash, dos objetos iguales pueden acabar en cubos distintos: un conjunto guardaría «duplicados» y un mapa no encontraría la clave.

```java pestaña
@Override
public boolean equals(Object otro) {
    if (this == otro) return true;
    if (!(otro instanceof Dinero d)) return false;
    return centimos == d.centimos && moneda.equals(d.moneda);
}

@Override
public int hashCode() {
    return Objects.hash(centimos, moneda);   // los mismos campos que equals
}
```

```python pestaña
def __eq__(self, otro: object) -> bool:
    if not isinstance(otro, Dinero):
        return NotImplemented                # deja que Python pruebe la otra comparación
    return (self._centimos, self._moneda) == (otro._centimos, otro._moneda)

def __hash__(self) -> int:
    return hash((self._centimos, self._moneda))   # los mismos campos que __eq__
```

Diferencias:

- **Java no avisa:** si redefines `equals` sin `hashCode`, compila y falla de forma silenciosa en las colecciones.
- **Python se protege:** al definir `__eq__` sin `__hash__`, la clase pasa a tener `__hash__ = None` y sus objetos no pueden ir en un conjunto. Comprobado en Python 3.15: `TypeError: cannot use 'A' as a set element (unhashable type: 'A')`.

## Reglas de `equals`

La documentación de `Object.equals` pide que la igualdad sea **reflexiva** (`a.equals(a)`), **simétrica** (si `a.equals(b)`, entonces `b.equals(a)`), **transitiva**, **consistente** (no cambia si los objetos no cambian) y que `a.equals(null)` sea `false`. La versión de arriba las cumple.

## Igualdad y objetos que cambian

Si un objeto cambia los campos que usa su hash **después** de entrar en un conjunto, el conjunto ya no lo encuentra. Por eso la igualdad de valor encaja mejor en objetos **inmutables**, como el `Dinero` de la práctica. Los `record` de Java y las `dataclass(frozen=True)` de Python generan igualdad y hash coherentes; se ven en el nivel Medio.

## Puntos clave

- `==` en Java e `is` en Python comparan identidad; `equals` y `==` (con `__eq__`) comparan valor.
- Si dos objetos son iguales, deben tener el mismo hash: redefine siempre los dos con los mismos campos.
- Java no avisa si olvidas `hashCode`; Python deja la clase sin hash si defines `__eq__` sin `__hash__`.
- `equals` debe ser reflexiva, simétrica, transitiva, consistente y falsa con `null`.
- La igualdad de valor encaja mejor en objetos inmutables.

## Referencias

- Oracle, [`Object.equals` y `Object.hashCode`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html) (Java 25).
- Documentación de Python, [`object.__eq__`](https://docs.python.org/3/reference/datamodel.html#object.__eq__) y [`object.__hash__`](https://docs.python.org/3/reference/datamodel.html#object.__hash__).
