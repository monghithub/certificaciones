# Práctica: gastos de envío sin cadenas

## Objetivos de aprendizaje

- **3.2.1** Repartir responsabilidades entre clases cohesionadas.
- **3.2.2** Calcular los gastos de envío pidiendo en lugar de preguntando.

## Qué vas a hacer

Un `Pedido` que calcula sus gastos de envío: gratis desde 50 €; si no, 3 € en la ciudad del almacén y 7 € fuera. El pedido no lee la dirección del cliente: le pregunta al cliente si vive en esa ciudad.

## El código

[//]: # (practica:32-principios)

```java pestaña
import java.util.List;

record Direccion(String ciudad, String codigoPostal) {
}

class Cliente {
    private final String nombre;
    private final Direccion direccion;

    Cliente(String nombre, Direccion direccion) {
        this.nombre = nombre;
        this.direccion = direccion;
    }

    // Pide, no preguntes: el cliente responde con sus propios datos
    boolean viveEn(String ciudad) {
        return direccion.ciudad().equals(ciudad);
    }

    String nombre() {
        return nombre;
    }
}

class Pedido {
    private final Cliente cliente;
    private final int importe;

    Pedido(Cliente cliente, int importe) {
        this.cliente = cliente;
        this.importe = importe;
    }

    // Deméter: el pedido habla con su cliente, no con la dirección del cliente
    int gastosDeEnvio(String ciudadDelAlmacen) {
        if (importe >= 5000) {
            return 0;
        }
        return cliente.viveEn(ciudadDelAlmacen) ? 300 : 700;
    }

    String describir(String ciudadDelAlmacen) {
        return cliente.nombre() + ": " + importe + " + envío " + gastosDeEnvio(ciudadDelAlmacen);
    }
}

public class Main {
    public static void main(String[] args) {
        Cliente ana = new Cliente("Ana", new Direccion("Zaragoza", "50001"));
        Cliente luis = new Cliente("Luis", new Direccion("Huesca", "22001"));
        for (Pedido p : List.of(new Pedido(ana, 2000), new Pedido(luis, 2000), new Pedido(luis, 6000))) {
            System.out.println(p.describir("Zaragoza"));
        }
    }
}
```

```python pestaña
from dataclasses import dataclass


@dataclass(frozen=True)
class Direccion:
    ciudad: str
    codigo_postal: str


class Cliente:
    def __init__(self, nombre: str, direccion: Direccion) -> None:
        self._nombre = nombre
        self._direccion = direccion

    # Pide, no preguntes: el cliente responde con sus propios datos
    def vive_en(self, ciudad: str) -> bool:
        return self._direccion.ciudad == ciudad

    def nombre(self) -> str:
        return self._nombre


class Pedido:
    def __init__(self, cliente: Cliente, importe: int) -> None:
        self._cliente = cliente
        self._importe = importe

    # Deméter: el pedido habla con su cliente, no con la dirección del cliente
    def gastos_de_envio(self, ciudad_del_almacen: str) -> int:
        if self._importe >= 5000:
            return 0
        return 300 if self._cliente.vive_en(ciudad_del_almacen) else 700

    def describir(self, ciudad_del_almacen: str) -> str:
        return f"{self._cliente.nombre()}: {self._importe} + envío {self.gastos_de_envio(ciudad_del_almacen)}"


ana = Cliente("Ana", Direccion("Zaragoza", "50001"))
luis = Cliente("Luis", Direccion("Huesca", "22001"))
for p in [Pedido(ana, 2000), Pedido(luis, 2000), Pedido(luis, 6000)]:
    print(p.describir("Zaragoza"))
```

Salida (la misma en los dos lenguajes):

```text
Ana: 2000 + envío 300
Luis: 2000 + envío 700
Luis: 6000 + envío 0
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **`Pedido` no conoce `Direccion`:** solo habla con su cliente. Ningún método encadena `getCliente().getDireccion()`.
2. **`Direccion` es un objeto de valor** (`record` y `dataclass(frozen=True)`): no tiene comportamiento que proteger y se compara por sus datos. Se trata en el módulo siguiente.
3. **Cohesión:** cada clase usa sus propios atributos en todos sus métodos.

## Ejercicios

1. La ciudad pasa a ser un objeto `Municipio` con nombre y provincia. ¿Cuántas clases tienes que tocar? Solo `Direccion` y `Cliente.viveEn`.
2. Añade un cliente con envío gratuito por ser socio. ¿Dónde va la regla? Discute si es del cliente («soy socio») o del pedido («calcula gastos»).
3. Escribe a propósito la versión con cadena (`pedido.cliente().direccion().ciudad()`) y repite el ejercicio 1. Cuenta las líneas que cambian.

### Preguntas de reflexión

- **¿No es más corto leer la ciudad directamente?** Sí, hoy. El coste aparece cuando cambia la estructura de la dirección y hay que buscar todas las cadenas.
- **¿Por qué `viveEn` recibe la ciudad en lugar de devolverla?** Porque así el cliente responde a una pregunta concreta y no expone cómo guarda su dirección.
