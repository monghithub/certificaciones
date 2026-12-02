# Práctica: pedidos, clientes y equipos

## Objetivos de aprendizaje

- **2.5.1** Reconocer asociación, agregación y composición en código.
- **2.5.2** Dibujar el diagrama de clases del programa.

## Qué vas a hacer

Un `Pedido` que conoce a su `Cliente` (asociación) y crea sus `Linea` (composición), y un `Equipo` que agrupa personas (agregación). Dos pedidos comparten el mismo cliente.

## El código

[//]: # (practica:25-relaciones)

```java pestaña
import java.util.ArrayList;
import java.util.List;

class Cliente { // asociación: el pedido conoce al cliente, pero el cliente vive por su cuenta
    private final String nombre;

    Cliente(String nombre) {
        this.nombre = nombre;
    }

    String nombre() {
        return nombre;
    }
}

class Linea { // composición: una línea solo existe dentro de su pedido
    private final String articulo;
    private final int unidades, precio;

    Linea(String articulo, int unidades, int precio) {
        this.articulo = articulo;
        this.unidades = unidades;
        this.precio = precio;
    }

    int importe() {
        return unidades * precio;
    }

    String describir() {
        return unidades + " x " + articulo + " = " + importe();
    }
}

class Pedido {
    private final Cliente cliente;                      // asociación
    private final List<Linea> lineas = new ArrayList<>(); // composición

    Pedido(Cliente cliente) {
        this.cliente = cliente;
    }

    void anadir(String articulo, int unidades, int precio) {
        lineas.add(new Linea(articulo, unidades, precio)); // el pedido crea sus líneas
    }

    int total() {
        int t = 0;
        for (Linea l : lineas) {
            t += l.importe();
        }
        return t;
    }

    void mostrar() {
        System.out.println("Pedido de " + cliente.nombre());
        for (Linea l : lineas) {
            System.out.println("  " + l.describir());
        }
        System.out.println("  Total: " + total());
    }
}

class Equipo { // agregación: agrupa personas que existen sin el equipo
    private final List<String> miembros = new ArrayList<>();

    void incorporar(String persona) {
        miembros.add(persona);
    }

    List<String> miembros() {
        return List.copyOf(miembros);
    }
}

public class Main {
    public static void main(String[] args) {
        Cliente ana = new Cliente("Ana");
        Pedido p1 = new Pedido(ana);
        p1.anadir("Taza", 2, 450);
        p1.anadir("Tetera", 1, 2000);
        p1.mostrar();
        Pedido p2 = new Pedido(ana); // el mismo cliente en otro pedido
        p2.anadir("Té", 3, 300);
        p2.mostrar();

        Equipo soporte = new Equipo();
        soporte.incorporar("Luis");
        soporte.incorporar("Marta");
        System.out.println("Soporte: " + String.join(", ", soporte.miembros()));
    }
}
```

```python pestaña
class Cliente:  # asociación: el pedido conoce al cliente, pero el cliente vive por su cuenta
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre


class Linea:  # composición: una línea solo existe dentro de su pedido
    def __init__(self, articulo: str, unidades: int, precio: int) -> None:
        self._articulo = articulo
        self._unidades = unidades
        self._precio = precio

    def importe(self) -> int:
        return self._unidades * self._precio

    def describir(self) -> str:
        return f"{self._unidades} x {self._articulo} = {self.importe()}"


class Pedido:
    def __init__(self, cliente: Cliente) -> None:
        self._cliente = cliente          # asociación
        self._lineas: list[Linea] = []   # composición

    def anadir(self, articulo: str, unidades: int, precio: int) -> None:
        self._lineas.append(Linea(articulo, unidades, precio))  # el pedido crea sus líneas

    def total(self) -> int:
        return sum(l.importe() for l in self._lineas)

    def mostrar(self) -> None:
        print(f"Pedido de {self._cliente.nombre}")
        for l in self._lineas:
            print("  " + l.describir())
        print(f"  Total: {self.total()}")


class Equipo:  # agregación: agrupa personas que existen sin el equipo
    def __init__(self) -> None:
        self._miembros: list[str] = []

    def incorporar(self, persona: str) -> None:
        self._miembros.append(persona)

    def miembros(self) -> list[str]:
        return list(self._miembros)


ana = Cliente("Ana")
p1 = Pedido(ana)
p1.anadir("Taza", 2, 450)
p1.anadir("Tetera", 1, 2000)
p1.mostrar()
p2 = Pedido(ana)  # el mismo cliente en otro pedido
p2.anadir("Té", 3, 300)
p2.mostrar()

soporte = Equipo()
soporte.incorporar("Luis")
soporte.incorporar("Marta")
print("Soporte:", ", ".join(soporte.miembros()))
```

Salida (la misma en los dos lenguajes):

```text
Pedido de Ana
  2 x Taza = 900
  1 x Tetera = 2000
  Total: 2900
Pedido de Ana
  3 x Té = 900
  Total: 900
Soporte: Luis, Marta
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **Las líneas no salen del pedido:** no hay ningún método que devuelva la lista `lineas` para modificarla. El pedido controla sus partes.
2. **El cliente es el mismo objeto en los dos pedidos:** si cambiara su nombre, los dos pedidos lo verían.
3. **`miembros()` devuelve una copia** (`List.copyOf` en Java, `list(...)` en Python): quien la recibe no puede añadir miembros al equipo por la puerta de atrás.

## Ejercicios

1. Dibuja en papel el diagrama de clases UML del programa: tres clases y sus relaciones con multiplicidad.
2. Añade a `Pedido` un método que devuelva sus líneas. ¿Cómo evitas que quien lo llame añada líneas sin pasar por `anadir`? Devuelve una copia o una vista de solo lectura.
3. Cambia `Equipo` para que guarde objetos `Persona` en lugar de textos, y crea una persona que esté en dos equipos. ¿Qué relación es? Agregación: la persona existe sin el equipo.

### Preguntas de reflexión

- **¿Por qué el pedido crea las líneas en `anadir` en vez de recibirlas hechas?** Para que nadie más tenga una referencia a ellas y pueda cambiarlas sin que el pedido lo sepa.
- **Si se borra un pedido, ¿qué pasa con el cliente?** Nada: sigue existiendo y puede tener otros pedidos.
