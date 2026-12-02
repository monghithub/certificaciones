# Práctica: empleados y responsables

## Objetivos de aprendizaje

- **2.2.1** Crear una subclase que inicializa su superclase.
- **2.2.2** Sobrescribir un método ampliando el de la superclase.
- **2.2.3** Comprobar la jerarquía hasta la raíz.

## Qué vas a hacer

Un `Empleado` con sueldo base y un `Responsable` que hereda de él y suma un complemento. La descripción textual (`toString` / `__str__`) está en la superclase y llama a `sueldo()`, que el responsable sobrescribe.

## El código

[//]: # (practica:22-herencia)

```java pestaña
class Empleado {
    private final String nombre;
    protected final int sueldoBase; // visible para las subclases

    Empleado(String nombre, int sueldoBase) {
        this.nombre = nombre;
        this.sueldoBase = sueldoBase;
    }

    int sueldo() {
        return sueldoBase;
    }

    String nombre() {
        return nombre;
    }

    @Override
    public String toString() {
        return nombre + " cobra " + sueldo();
    }
}

class Responsable extends Empleado {
    private final int complemento;

    Responsable(String nombre, int sueldoBase, int complemento) {
        super(nombre, sueldoBase); // primero se construye la parte de Empleado
        this.complemento = complemento;
    }

    @Override
    int sueldo() {
        return super.sueldo() + complemento; // reutiliza el cálculo de la superclase
    }
}

public class Main {
    public static void main(String[] args) {
        Empleado eva = new Empleado("Eva", 2000);
        Responsable raul = new Responsable("Raúl", 2000, 600);
        System.out.println(eva);
        System.out.println(raul);
        System.out.println("¿Raúl es un Empleado? " + (raul instanceof Empleado ? "sí" : "no"));
        System.out.println("Superclase de Responsable: " + Responsable.class.getSuperclass().getSimpleName());
        System.out.println("Superclase de Empleado: " + Empleado.class.getSuperclass().getSimpleName());
    }
}
```

```python pestaña
class Empleado:
    def __init__(self, nombre: str, sueldo_base: int) -> None:
        self._nombre = nombre
        self._sueldo_base = sueldo_base

    def sueldo(self) -> int:
        return self._sueldo_base

    def nombre(self) -> str:
        return self._nombre

    def __str__(self) -> str:
        return f"{self._nombre} cobra {self.sueldo()}"


class Responsable(Empleado):
    def __init__(self, nombre: str, sueldo_base: int, complemento: int) -> None:
        super().__init__(nombre, sueldo_base)  # inicializa la parte de Empleado
        self._complemento = complemento

    def sueldo(self) -> int:
        return super().sueldo() + self._complemento  # reutiliza el cálculo de la superclase


eva = Empleado("Eva", 2000)
raul = Responsable("Raúl", 2000, 600)
print(eva)
print(raul)
print("¿Raúl es un Empleado?", "sí" if isinstance(raul, Empleado) else "no")
print("Superclase de Responsable:", Responsable.__base__.__name__)
print("Superclase de Empleado:", Empleado.__base__.__name__)
```

Salida:

```java pestaña
Eva cobra 2000
Raúl cobra 2600
¿Raúl es un Empleado? sí
Superclase de Responsable: Empleado
Superclase de Empleado: Object
```

```python pestaña
Eva cobra 2000
Raúl cobra 2600
¿Raúl es un Empleado? sí
Superclase de Responsable: Empleado
Superclase de Empleado: object
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **Raúl cobra 2600:** `toString`/`__str__` está en `Empleado`, pero llama a `sueldo()`, y como Raúl es un `Responsable` se ejecuta la versión sobrescrita. Es despacho dinámico, el tema del módulo siguiente.
2. **La raíz se escribe distinto:** `Object` en Java y `object` en Python. Es la única diferencia entre las dos salidas.
3. **`protected` en Java:** `sueldoBase` lo puede leer `Responsable`, pero no otras clases fuera del paquete.

## Ejercicios

1. Quita `super(nombre, sueldoBase)` del constructor de `Responsable` en Java y lee el error del compilador. Haz lo mismo con `super().__init__` en Python y observa en qué momento falla.
2. Escribe mal el nombre del método sobrescrito en Java (`suledo`) con y sin `@Override`. ¿En qué caso te avisa el compilador?
3. Añade una clase `Becario` con un sueldo fijo que no depende del sueldo base. ¿Es de verdad un `Empleado`? Discute si la herencia encaja.

### Preguntas de reflexión

- **¿Por qué `toString` usa `sueldo()` y no `sueldoBase`?** Para que cada subclase aporte su cálculo: si leyera el atributo, el responsable mostraría el sueldo sin complemento.
- **¿Qué pasa si mañana `Empleado` cambia cómo calcula el sueldo base?** `Responsable` lo recibe sin cambios, porque amplía con `super` en lugar de copiar.
