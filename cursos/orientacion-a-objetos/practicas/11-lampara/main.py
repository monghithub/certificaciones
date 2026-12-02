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
