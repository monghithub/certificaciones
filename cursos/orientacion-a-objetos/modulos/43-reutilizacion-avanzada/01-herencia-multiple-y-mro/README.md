# Herencia múltiple y MRO

## Objetivos de aprendizaje

- **4.3.1** Usar la herencia múltiple de Python y su orden de resolución (MRO).

## El diamante

Python permite heredar de varias clases. El caso delicado es el **diamante**: dos clases heredan de la misma base y una cuarta hereda de las dos.

```mermaid
flowchart BT
    I["📄 <b>Informe</b>"] --> R["📝 <b>Registrable</b>"]
    I --> E["📤 <b>Exportable</b>"]
    R --> B["🧱 <b>Base</b>"]
    E --> B
    class I proceso
    class R,E accion
    class B dato
```

```nodos
I:
  titulo: Informe
  texto: Hereda de Registrable y de Exportable, en ese orden.
R:
  titulo: Registrable
  texto: Primera superclase en la declaración de Informe.
E:
  titulo: Exportable
  texto: Segunda superclase. Comparte la base con Registrable.
B:
  concepto: mro
  texto: La base común del diamante. Con el MRO, su método se ejecuta una sola vez y al final.
```

¿En qué orden se buscan los métodos? En el **MRO** (*method resolution order*), que Python calcula con el algoritmo **C3**:

```python
print([c.__name__ for c in Informe.__mro__])
# ['Informe', 'Registrable', 'Exportable', 'Base', 'object']
```

C3 respeta dos reglas: una clase va **antes que sus superclases**, y las superclases de una misma clase se mantienen **en el orden en que se declararon**. Por eso `Base` aparece una sola vez, después de las dos que heredan de ella.

## `super()` sigue el MRO

`super()` no llama a «la superclase», sino a **la siguiente clase del MRO del objeto**. Así, cada clase del diamante puede llamar a `super()` y todas se ejecutan **una vez**, en orden:

```python
class Registrable(Base):
    def etiqueta(self) -> list[str]:
        return ["registrable"] + super().etiqueta()   # en un Informe, la siguiente es Exportable

class Exportable(Base):
    def etiqueta(self) -> list[str]:
        return ["exportable"] + super().etiqueta()

print(Informe().etiqueta())   # ['registrable', 'exportable', 'base']
```

Para que funcione, todas las clases deben ser **cooperativas**: llamar a `super()` con firmas compatibles (en `__init__`, aceptar y reenviar `**kwargs`).

## Cuando el MRO es imposible

Si el orden pedido contradice las reglas, Python no crea la clase:

```python
class X: pass
class Y(X): pass
class Z(X, Y): pass
# TypeError: Cannot create a consistent method resolution order (MRO) for bases X, Y
```

`Z` pide `X` antes que `Y`, pero `Y` es subclase de `X` y debe ir antes. Comprobado en Python 3.15.

## Java

Java no permite heredar de varias **clases**, precisamente para evitar estos problemas con el estado y la implementación. Sí permite implementar varias **interfaces**, y desde Java 8 las interfaces pueden traer código (métodos `default`), con sus propios conflictos: es la lección siguiente.

## Puntos clave

- Python permite herencia múltiple; el caso delicado es el diamante.
- El MRO (algoritmo C3) fija el orden de búsqueda: subclases antes que superclases y orden de declaración.
- `super()` llama a la siguiente clase del MRO del objeto, no a la superclase directa.
- Con clases cooperativas, cada método del diamante se ejecuta una sola vez.
- Si el orden pedido es contradictorio, Python lanza `TypeError` al crear la clase. Java no tiene herencia múltiple de clases.

## Referencias

- Documentación de Python, [Multiple Inheritance](https://docs.python.org/3/tutorial/classes.html#multiple-inheritance), [The Python 2.3 Method Resolution Order](https://docs.python.org/3/howto/mro.html) y [`type.__mro__`](https://docs.python.org/3/reference/datamodel.html#type.__mro__).
