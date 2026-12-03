# Práctica: la hucha con secreto

## Lo que vas a aprender

- **2.1.1** Guardar en secreto las monedas de la hucha.
- **2.1.2** Hacer que la hucha cuide sus reglas: nada de monedas negativas ni de sacar más de las que hay.
- **2.1.3** Mirar las monedas sin poder cambiarlas desde fuera.

## Qué vas a hacer

Vas a programar la hucha de Lía:

- 🔒 Las monedas y el nombre de su dueña son secretos.
- 🎮 Solo se puede `meter` y `sacar`. Los dos métodos cuidan las reglas y avisan si algo no vale.
- 🔓 Las monedas se pueden mirar (`getMonedas()` en Java, la propiedad `monedas` en Python), pero no cambiar.

En Java hay dos ficheros: `Hucha.java` y `Main.java`. Guárdalos en la misma carpeta.

## El código

[//]: # (practica:21-hucha)

```java pestaña
// ---- Hucha.java ----
class Hucha {
    private String duena;
    private int monedas = 0;

    Hucha(String duena) {
        this.duena = duena;
    }

    void meter(int cantidad) {
        if (cantidad > 0) {
            monedas = monedas + cantidad;
        } else {
            IO.println("¡Ups! Solo se pueden meter monedas de verdad");
        }
    }

    void sacar(int cantidad) {
        if (cantidad <= monedas) {
            monedas = monedas - cantidad;
        } else {
            IO.println("¡Ups! " + duena + " solo tiene " + monedas + " monedas");
        }
    }

    int getMonedas() {
        return monedas;
    }
}

// ---- Main.java ----
void main() {
    var hucha = new Hucha("Lía");
    hucha.meter(5);
    hucha.meter(-3);
    hucha.sacar(10);
    hucha.sacar(2);
    IO.println("Monedas: " + hucha.getMonedas());
}
```

```python pestaña
class Hucha:
    def __init__(self, duena: str) -> None:
        self._duena = duena
        self._monedas = 0

    def meter(self, cantidad: int) -> None:
        if cantidad > 0:
            self._monedas = self._monedas + cantidad
        else:
            print("¡Ups! Solo se pueden meter monedas de verdad")

    def sacar(self, cantidad: int) -> None:
        if cantidad <= self._monedas:
            self._monedas = self._monedas - cantidad
        else:
            print(f"¡Ups! {self._duena} solo tiene {self._monedas} monedas")

    @property
    def monedas(self) -> int:
        return self._monedas


hucha = Hucha("Lía")
hucha.meter(5)
hucha.meter(-3)
hucha.sacar(10)
hucha.sacar(2)
print(f"Monedas: {hucha.monedas}")
```

Salida (la misma en los dos lenguajes):

```text
¡Ups! Solo se pueden meter monedas de verdad
¡Ups! Lía solo tiene 5 monedas
Monedas: 3
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Las reglas se cumplen:** meter −3 monedas no vale y sacar 10 tampoco, porque solo hay 5. La hucha dice que no y avisa.
2. **Mirar sin tocar:** `getMonedas()` y `monedas` dejan ver cuántas hay, pero no hay forma de poner un número a mano.
3. **Solo acciones con sentido:** no hay `setMonedas`. Las monedas cambian solo con `meter` y `sacar`.

## Retos

1. En `Main.java`, escribe `hucha.monedas = 1000;` y ejecútalo. Lee el error. Haz lo mismo en Python con `hucha.monedas = 1000`.
2. Ahora en Python escribe `hucha._monedas = 1000`. ¿Funciona? ¿Por qué no deberías hacerlo?
3. Añade un límite: la hucha no admite más de 50 monedas. Pista: cambia `meter` para que diga que no si se pasa.
4. Añade un getter para el nombre de la dueña. ¿Tendría sentido un setter? ¿Por qué?

### Preguntas para pensar

1. ¿Por qué no hay un método `setMonedas`? *Porque permitiría poner cualquier número, como abrir la tapa. Las monedas solo deben cambiar al meter o sacar.*
2. ¿Qué diferencia hay entre `private` de Java y `_` de Python? *Java impide tocarlo desde fuera; Python solo avisa, y los programadores respetan el aviso.*
