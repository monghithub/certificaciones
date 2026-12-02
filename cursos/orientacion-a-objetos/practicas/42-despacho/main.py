from dataclasses import dataclass
from functools import singledispatch


@dataclass(frozen=True)
class Rect:
    ancho: int
    alto: int


@dataclass(frozen=True)
class Circulo:
    radio: int


@dataclass(frozen=True)
class Tri:
    base: int
    altura: int


type Forma = Rect | Circulo | Tri  # unión cerrada: el verificador avisa si falta un caso


# Coincidencia de patrones estructurales (Python 3.10+)
def describir(f: Forma) -> str:
    match f:
        case Rect(ancho=a, alto=h) if a == h:
            return f"cuadrado de lado {a}"
        case Rect(ancho=a, alto=h):
            return f"rectángulo {a}x{h}"
        case Circulo(radio=r):
            return f"círculo de radio {r}"
        case Tri(base=b, altura=h):
            return f"triángulo {b}x{h}"


# Despacho por tipo del argumento: una operación nueva sin tocar las clases (como el visitante)
@singledispatch
def a_json(f: object) -> str:
    raise TypeError(f"forma no admitida: {type(f).__name__}")


@a_json.register
def _(f: Rect) -> str:
    return f'{{"rect":[{f.ancho},{f.alto}]}}'


@a_json.register
def _(f: Circulo) -> str:
    return f'{{"circulo":{f.radio}}}'


@a_json.register
def _(f: Tri) -> str:
    return f'{{"tri":[{f.base},{f.altura}]}}'


formas: list[Forma] = [Rect(2, 3), Rect(4, 4), Circulo(5), Tri(6, 2)]
for forma in formas:
    print(f"{describir(forma)} -> {a_json(forma)}")
