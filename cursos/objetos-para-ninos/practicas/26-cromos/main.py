from dataclasses import dataclass


@dataclass
class Cromo:
    dinosaurio: str
    numero: int


class Album:
    albumes_creados = 0

    def __init__(self, duena: str) -> None:
        self.duena = duena
        self.cromos: list[Cromo] = []
        Album.albumes_creados = Album.albumes_creados + 1

    def pegar(self, cromo: Cromo) -> None:
        if cromo in self.cromos:
            print(f"¡Repe! {cromo}")
        else:
            self.cromos.append(cromo)

    def __str__(self) -> str:
        return f"Álbum de {self.duena} con {len(self.cromos)} cromos"


cromo1 = Cromo("Triceratops", 7)
cromo2 = Cromo("Triceratops", 7)
print(cromo1 is cromo2)
print(cromo1 == cromo2)

de_lia = Album("Lía")
de_teo = Album("Teo")
de_lia.pegar(cromo1)
de_lia.pegar(Cromo("Diplodocus", 12))
de_lia.pegar(cromo2)
de_teo.pegar(Cromo("Estegosaurio", 3))

print(de_lia)
print(de_teo)
print(f"Álbumes creados: {Album.albumes_creados}")
