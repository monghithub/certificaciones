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
