# Práctica: una cuenta bancaria

## Objetivos de aprendizaje

- **1.2.1** Crear varias instancias de una clase.
- **1.2.2** Definir y usar atributos y métodos.
- **1.2.3** Construir objetos con y sin datos opcionales.
- **1.2.4** Comprobar un alias y provocar el error de la ausencia de objeto.

## Qué vas a hacer

Una clase `Cuenta` con titular y saldo en céntimos. Los céntimos se guardan como enteros para no arrastrar errores de redondeo de los decimales en coma flotante. El programa:

1. crea dos cuentas, una con saldo inicial y otra sin él;
2. ingresa dinero e intenta retirar más del que hay;
3. crea un alias y comprueba que es el mismo objeto;
4. envía un mensaje a una variable sin objeto y captura el error.

## El código

[//]: # (practica:12-cuenta)

```java pestaña
class Cuenta {
    private final String titular;
    private int saldo; // en céntimos, para no arrastrar errores de redondeo

    Cuenta(String titular, int saldoInicial) {
        this.titular = titular;
        this.saldo = saldoInicial;
    }

    Cuenta(String titular) {
        this(titular, 0); // un constructor llama a otro
    }

    void ingresar(int cantidad) {
        saldo += cantidad;
    }

    boolean retirar(int cantidad) {
        if (cantidad > saldo) {
            return false;
        }
        saldo -= cantidad;
        return true;
    }

    String describir() {
        return titular + " tiene " + saldo + " céntimos";
    }
}

public class Main {
    public static void main(String[] args) {
        Cuenta ana = new Cuenta("Ana", 5000);
        Cuenta luis = new Cuenta("Luis");

        ana.ingresar(1500);
        System.out.println("¿Retira 10000? " + (ana.retirar(10000) ? "sí" : "no"));
        System.out.println(ana.describir());
        System.out.println(luis.describir());

        Cuenta otraVariable = ana;   // copia la referencia, no la cuenta
        otraVariable.ingresar(500);
        System.out.println(ana.describir());
        System.out.println("¿Mismo objeto? " + (otraVariable == ana ? "sí" : "no"));

        Cuenta sinCuenta = null;
        try {
            sinCuenta.ingresar(100);
        } catch (NullPointerException e) {
            System.out.println("Error: no hay ninguna cuenta a la que enviar el mensaje");
        }
    }
}
```

```python pestaña
class Cuenta:
    def __init__(self, titular: str, saldo_inicial: int = 0) -> None:
        self.titular = titular
        self.saldo = saldo_inicial  # en céntimos, para no arrastrar errores de redondeo

    def ingresar(self, cantidad: int) -> None:
        self.saldo += cantidad

    def retirar(self, cantidad: int) -> bool:
        if cantidad > self.saldo:
            return False
        self.saldo -= cantidad
        return True

    def describir(self) -> str:
        return f"{self.titular} tiene {self.saldo} céntimos"


ana = Cuenta("Ana", 5000)
luis = Cuenta("Luis")

ana.ingresar(1500)
print("¿Retira 10000?", "sí" if ana.retirar(10000) else "no")
print(ana.describir())
print(luis.describir())

otra_variable = ana  # copia la referencia, no la cuenta
otra_variable.ingresar(500)
print(ana.describir())
print("¿Mismo objeto?", "sí" if otra_variable is ana else "no")

sin_cuenta = None
try:
    sin_cuenta.ingresar(100)
except AttributeError:
    print("Error: no hay ninguna cuenta a la que enviar el mensaje")
```

Salida (la misma en los dos lenguajes):

```text
¿Retira 10000? no
Ana tiene 6500 céntimos
Luis tiene 0 céntimos
Ana tiene 7000 céntimos
¿Mismo objeto? sí
Error: no hay ninguna cuenta a la que enviar el mensaje
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **Dos constructores en Java, uno en Python:** `new Cuenta("Luis")` usa el constructor que delega en el principal con `this(titular, 0)`. En Python lo resuelve el valor por defecto `saldo_inicial: int = 0`.
2. **El objeto protege su regla:** `retirar` devuelve `false`/`False` y no deja el saldo en negativo. Quien llama no tiene que comprobarlo antes.
3. **Alias:** el ingreso de 500 a través de `otraVariable` aparece en la cuenta de Ana.
4. **Ausencia de objeto:** `try`/`catch` (Java) y `try`/`except` (Python) capturan el error para que el programa siga. Normalmente no se captura: se corrige el código que dejó la variable sin objeto.

## Ejercicios

1. Añade un método `transferir(destino, cantidad)` que retire de una cuenta e ingrese en otra solo si hay saldo. Prueba a transferir de Ana a Luis.
2. Haz que el ingreso de una cantidad negativa no cambie el saldo. ¿En qué clase va la comprobación? En `Cuenta`: es su regla.
3. Quita el `try` del final y ejecuta. Lee el mensaje de error completo en los dos lenguajes y localiza la línea que señala.

### Preguntas de reflexión

- **¿Por qué `transferir` recibe otra cuenta y no un nombre de titular?** Porque las cuentas colaboran enviándose mensajes: la de origen pide a la de destino que ingrese.
- **Si pasas `ana` a `transferir` como destino, ¿se copia la cuenta?** No: se pasa la referencia, y el ingreso se ve en `ana`.
