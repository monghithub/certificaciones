from typing import Protocol


class Canal(Protocol):
    def enviar(self, destino: str, texto: str) -> None: ...


class Avisador:
    def __init__(self, canal: Canal) -> None:  # la dependencia llega desde fuera: en las pruebas, un canal falso
        self._canal = canal

    def avisar_retraso(self, clientes: list[str], dias: int) -> int:
        if dias <= 0:
            raise ValueError(f"días no válidos: {dias}")
        for c in clientes:
            self._canal.enviar(c, f"Tu pedido llega con {dias} días de retraso")
        return len(clientes)
