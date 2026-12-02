# Práctica: un producto que protege su stock

## Objetivos de aprendizaje

- **2.1.1** Ocultar los atributos en Java y en Python.
- **2.1.2** Mantener los invariantes de precio y stock.
- **2.1.3** Elegir entre setter, propiedad y método de negocio.

## Qué vas a hacer

Una clase `Producto` con dos invariantes (precio y stock nunca negativos). El precio se cambia con un setter (Java) o una propiedad (Python) que valida. El stock no tiene setter: solo cambia vendiendo o reponiendo.

## El código

[//]: # (practica:21-encapsulacion)

```java pestaña
class Producto {
    private final String nombre;
    private int precio; // en céntimos; invariante: nunca negativo
    private int stock;  // invariante: nunca negativo

    Producto(String nombre, int precio, int stock) {
        if (precio < 0 || stock < 0) {
            throw new IllegalArgumentException("precio y stock no pueden ser negativos");
        }
        this.nombre = nombre;
        this.precio = precio;
        this.stock = stock;
    }

    int getPrecio() {
        return precio;
    }

    void setPrecio(int precio) {
        if (precio < 0) {
            throw new IllegalArgumentException("precio negativo: " + precio);
        }
        this.precio = precio;
    }

    // No hay setStock: el stock solo cambia vendiendo o reponiendo
    boolean vender(int unidades) {
        if (unidades <= 0 || unidades > stock) {
            return false;
        }
        stock -= unidades;
        return true;
    }

    void reponer(int unidades) {
        if (unidades <= 0) {
            throw new IllegalArgumentException("unidades no válidas: " + unidades);
        }
        stock += unidades;
    }

    String describir() {
        return nombre + ": " + precio + " céntimos, " + stock + " en stock";
    }
}

public class Main {
    public static void main(String[] args) {
        Producto taza = new Producto("Taza", 450, 10);
        System.out.println("¿Vende 3? " + (taza.vender(3) ? "sí" : "no"));
        System.out.println("¿Vende 20? " + (taza.vender(20) ? "sí" : "no"));
        taza.setPrecio(500);
        System.out.println(taza.describir());
        try {
            taza.setPrecio(-1);
        } catch (IllegalArgumentException e) {
            System.out.println("Rechazado: " + e.getMessage());
        }
        System.out.println(taza.describir());
    }
}
```

```python pestaña
class Producto:
    def __init__(self, nombre: str, precio: int, stock: int) -> None:
        if precio < 0 or stock < 0:
            raise ValueError("precio y stock no pueden ser negativos")
        self._nombre = nombre
        self._precio = precio  # en céntimos; invariante: nunca negativo
        self._stock = stock    # invariante: nunca negativo

    @property
    def precio(self) -> int:
        return self._precio

    @precio.setter
    def precio(self, precio: int) -> None:
        if precio < 0:
            raise ValueError(f"precio negativo: {precio}")
        self._precio = precio

    # Sin setter para el stock: solo cambia vendiendo o reponiendo
    def vender(self, unidades: int) -> bool:
        if unidades <= 0 or unidades > self._stock:
            return False
        self._stock -= unidades
        return True

    def reponer(self, unidades: int) -> None:
        if unidades <= 0:
            raise ValueError(f"unidades no válidas: {unidades}")
        self._stock += unidades

    def describir(self) -> str:
        return f"{self._nombre}: {self._precio} céntimos, {self._stock} en stock"


taza = Producto("Taza", 450, 10)
print("¿Vende 3?", "sí" if taza.vender(3) else "no")
print("¿Vende 20?", "sí" if taza.vender(20) else "no")
taza.precio = 500  # parece una asignación, pero ejecuta el setter
print(taza.describir())
try:
    taza.precio = -1
except ValueError as e:
    print("Rechazado:", e)
print(taza.describir())
```

Salida (la misma en los dos lenguajes):

```text
¿Vende 3? sí
¿Vende 20? no
Taza: 500 céntimos, 7 en stock
Rechazado: precio negativo: -1
Taza: 500 céntimos, 7 en stock
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **Vender 20 no cambia nada:** `vender` devuelve `false`/`False` y el stock sigue en 7.
2. **El precio negativo se rechaza** con una excepción y el objeto queda como estaba.
3. **En Python, `taza.precio = 500` parece una asignación** pero ejecuta el setter de la propiedad.

## Ejercicios

1. Añade un descuento en porcentaje (0–100) con su validación. ¿Setter o método? Si se aplica por una campaña, un método `aplicarDescuento` expresa mejor la acción.
2. En Python, intenta `taza._stock = -5` desde fuera. Funciona: comprueba que el guion bajo es solo una convención. En Java, intenta lo mismo con `taza.stock` y lee el error del compilador.
3. Convierte `nombre` en solo lectura en Python con una propiedad sin setter y comprueba el error al asignarlo.

### Preguntas de reflexión

- **¿Por qué no hay `setStock`?** Porque el stock cambia por acciones del negocio que tienen sus propias reglas; un setter las saltaría.
- **¿Qué ganas con la propiedad de Python frente a un método `set_precio`?** El código que ya usaba `taza.precio` no cambia al añadir la validación.
