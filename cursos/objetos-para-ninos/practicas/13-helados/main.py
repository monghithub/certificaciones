class Helado:
    def __init__(self, sabor: str, bolas: int) -> None:
        self.sabor = sabor
        self.bolas = bolas

    def poner_bola(self) -> None:
        self.bolas = self.bolas + 1

    def describir(self) -> str:
        return f"Helado de {self.sabor} con {self.bolas} bolas"


de_lia = Helado("fresa", 1)
de_teo = Helado("chocolate", 2)
de_lia.poner_bola()
print(de_lia.describir())
print(de_teo.describir())

de_su_hermana = de_lia   # otra etiqueta para el mismo helado
de_su_hermana.poner_bola()
print(de_lia.describir())

postre: Helado | None = None   # etiqueta vacía: no apunta a ningún helado
if postre is None:
    print("Todavía no hay postre")
