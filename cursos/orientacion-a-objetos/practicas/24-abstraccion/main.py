from abc import ABC, abstractmethod
from typing import Protocol


# Protocolo: solo el contrato. Cualquier clase con ese método lo cumple, sin declararlo.
class Canal(Protocol):
    def enviar(self, destino: str, texto: str) -> str: ...


# Clase abstracta: comparte código y deja huecos para las subclases
class CanalConRegistro(ABC):
    def __init__(self) -> None:
        self._enviados = 0

    def enviar(self, destino: str, texto: str) -> str:
        self._enviados += 1
        return f"#{self._enviados} {self._entregar(destino, texto)}"

    @abstractmethod
    def _entregar(self, destino: str, texto: str) -> str: ...


class Correo(CanalConRegistro):
    def _entregar(self, destino: str, texto: str) -> str:
        return f"correo a {destino}: {texto}"


class Sms(CanalConRegistro):
    def _entregar(self, destino: str, texto: str) -> str:
        return f"SMS a {destino}: {texto[:12]}"


class Avisador:
    def __init__(self, canales: list[Canal]) -> None:
        self._canales = canales

    def avisar(self, destino: str, texto: str) -> None:
        for c in self._canales:
            print(c.enviar(destino, texto))  # no sabe qué canal concreto es


avisador = Avisador([Correo(), Sms()])
avisador.avisar("ana", "Tu pedido ha salido")
avisador.avisar("ana", "Entrega mañana")
try:
    CanalConRegistro()
except TypeError:
    print("¿Se puede instanciar CanalConRegistro? no (TypeError)")
