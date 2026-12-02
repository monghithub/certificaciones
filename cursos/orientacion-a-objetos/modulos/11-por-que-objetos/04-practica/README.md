# Práctica: la lámpara y el interruptor

## Objetivos de aprendizaje

- **1.1.2** Reconocer el estado, el comportamiento y la identidad de objetos reales en código.
- **1.1.3** Seguir los mensajes entre dos objetos que colaboran.

## Qué vas a hacer

Ejecutar un programa con dos clases, `Lampara` e `Interruptor`, y comprobar que:

- cada lámpara tiene su propio estado (la del salón no cambia al pulsar el interruptor de la cocina);
- el interruptor no toca el estado de la lámpara: le envía mensajes.

Todavía no hace falta entender cada línea de la sintaxis: las clases, los atributos y los constructores se explican en el módulo siguiente. Fíjate en quién envía cada mensaje.

## Requisitos

Docker, o bien Java 25 y Python 3.15 instalados. Las imágenes que usa el curso son `eclipse-temurin:25.0.5.1_2-jdk` y `python:3.15.2-slim`.

## El código

Guarda el código Java en `Main.java` y el de Python en `main.py`, en la misma carpeta.

[//]: # (practica:11-lampara)

```java pestaña
class Lampara {
    private final String lugar;
    private boolean encendida = false;

    Lampara(String lugar) {
        this.lugar = lugar;
    }

    void encender() {
        encendida = true;
    }

    void apagar() {
        encendida = false;
    }

    boolean estaEncendida() {
        return encendida;
    }

    String describir() {
        return lugar + ": " + (encendida ? "encendida" : "apagada");
    }
}

class Interruptor {
    private final Lampara lampara;

    Interruptor(Lampara lampara) {
        this.lampara = lampara;
    }

    void pulsar() {
        if (lampara.estaEncendida()) {
            lampara.apagar();
        } else {
            lampara.encender();
        }
    }
}

public class Main {
    public static void main(String[] args) {
        Lampara cocina = new Lampara("cocina");
        Lampara salon = new Lampara("salón");
        Interruptor interruptor = new Interruptor(cocina);

        interruptor.pulsar();
        System.out.println(cocina.describir());
        System.out.println(salon.describir());
        interruptor.pulsar();
        System.out.println(cocina.describir());
    }
}
```

```python pestaña
class Lampara:
    def __init__(self, lugar: str) -> None:
        self._lugar = lugar
        self._encendida = False

    def encender(self) -> None:
        self._encendida = True

    def apagar(self) -> None:
        self._encendida = False

    def esta_encendida(self) -> bool:
        return self._encendida

    def describir(self) -> str:
        return f"{self._lugar}: {'encendida' if self._encendida else 'apagada'}"


class Interruptor:
    def __init__(self, lampara: Lampara) -> None:
        self._lampara = lampara

    def pulsar(self) -> None:
        if self._lampara.esta_encendida():
            self._lampara.apagar()
        else:
            self._lampara.encender()


cocina = Lampara("cocina")
salon = Lampara("salón")
interruptor = Interruptor(cocina)

interruptor.pulsar()
print(cocina.describir())
print(salon.describir())
interruptor.pulsar()
print(cocina.describir())
```

Salida (la misma en los dos lenguajes):

```text
cocina: encendida
salón: apagada
cocina: apagada
```

[//]: # (/practica)

## Ejecutarlo

```bash
# Java 25 ejecuta un fichero fuente sin compilarlo antes
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

Con Java y Python instalados basta con `java Main.java` y `python main.py`.

## Qué observar

1. **Identidad:** `cocina` y `salon` son dos objetos de la misma clase. Al pulsar el interruptor solo cambia `cocina`.
2. **Mensajes:** `pulsar()` envía a la lámpara `estaEncendida()` y después `encender()` o `apagar()`. El interruptor no lee ni escribe `encendida`.
3. **Estado privado:** en Java, `private` impide que otra clase cambie `encendida`. En Python, el guion bajo de `_encendida` avisa de que es interno; el lenguaje no lo impide, es una convención. El nivel Básico lo explica a fondo.

## Ejercicios

1. Crea una segunda lámpara en el salón con su propio interruptor y púlsalo dos veces. La salida de la cocina no debe cambiar.
2. Añade a `Lampara` un contador de veces que se ha encendido y muéstralo en `describir()`. ¿Qué clase has tenido que tocar? Solo la lámpara: el interruptor sigue enviando los mismos mensajes.
3. Haz que un interruptor controle **dos** lámparas a la vez. Pista: guarda las dos en el interruptor y envía el mensaje a cada una.

### Preguntas de reflexión

- **¿Por qué el interruptor no cambia directamente el atributo de la lámpara?** Porque así la regla de cómo encenderse vive en un solo sitio: si la lámpara añade una comprobación, el interruptor no cambia.
- **¿Son la misma lámpara dos objetos con el mismo lugar y apagados?** No: tienen el mismo estado, pero cada uno tiene su identidad.
