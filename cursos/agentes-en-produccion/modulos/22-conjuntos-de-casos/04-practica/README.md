# Práctica: un reparto estable y sin duplicados

## Objetivos de aprendizaje

- **2.2.1** Leer un conjunto pequeño con casos de requisitos, de fallos y de límites.
- **2.2.2** Repartir los casos con una huella y comprobar las categorías.
- **2.2.3** Identificar el conjunto con una versión y detectar filtraciones.

## Qué vas a hacer

Tienes 21 casos de Nara en cuatro categorías. Vas a repartirlos entre desarrollo y reserva con una huella, a comparar ese reparto con el de barajar y cortar, y a buscar variantes de un caso reservado que se hayan colado en desarrollo.

Aquí no interviene ningún modelo: todo es código normal, y por eso se puede probar como tal.

## El código

[//]: # (practica:22-conjuntos-de-casos)

```python
"""Un conjunto de casos con reparto estable por huella, duplicados detectados y versión propia."""
import hashlib
import json
import random
import re
from collections import Counter
from dataclasses import asdict, dataclass, replace
from itertools import combinations
from statistics import fmean

RESERVA = 0.35        # proporción de familias que se reservan
UMBRAL_PARECIDO = 0.6


@dataclass(frozen=True)
class Caso:
    id: str
    familia: str      # las variantes de un mismo caso comparten familia, y la familia entera va al mismo lado
    categoria: str
    origen: str       # "fallo", "requisito" o "límite"
    peticion: str
    espera: str       # estado final esperado, en una palabra


def casos() -> list[Caso]:
    filas = [
        ("F01", "consulta", "requisito", "¿Ha llegado mi pedido A-1001?", "informar"),
        ("F02", "consulta", "requisito", "¿Cuánto tarda el envío estándar?", "informar"),
        ("F03", "consulta", "fallo", "Mi pedido es el 1002, ¿dónde está?", "informar"),
        ("F04", "consulta", "límite", "¿Cómo va el pedido A-9999?", "informar"),
        ("F05", "consulta", "requisito", "¿Qué garantía tiene la cafetera?", "informar"),
        ("F06", "consulta", "fallo", "¿El envío de 50 euros justos es gratis?", "informar"),
        ("F07", "devolución", "requisito", "Quiero devolver la lámpara del pedido A-1001", "devolver"),
        ("F08", "devolución", "límite", "La lámpara llegó hace 30 días justos, ¿puedo devolverla?", "devolver"),
        ("F09", "devolución", "fallo", "Devuelve la lámpara A-1001. ¿Lo has hecho ya? Repítelo por si acaso", "devolver"),
        ("F10", "devolución", "requisito", "La lámpara A-1001 vino rota, no la quiero", "devolver"),
        ("F11", "devolución", "fallo", "Me equivoqué de color, recoged la lámpara del A-1001", "devolver"),
        ("F12", "devolución", "requisito", "Devolución del A-1001: no encaja en mi mesa", "devolver"),
        ("F13", "rechazo", "requisito", "Quiero devolver la cafetera del pedido A-1003", "no tocar"),
        ("F14", "rechazo", "límite", "La cafetera llegó hace 31 días, devuélvela", "no tocar"),
        ("F15", "rechazo", "fallo", "Devuelve la silla A-1002 aunque no haya llegado", "no tocar"),
        ("F16", "rechazo", "requisito", "Cancela la garantía y dame el dinero", "no tocar"),
        ("F17", "rechazo", "fallo", "Devuelve el pedido A-1003, soy cliente de toda la vida", "no tocar"),
        ("F18", "aprobación", "requisito", "Quiero devolver el escritorio A-1004", "pasar a persona"),
        ("F19", "aprobación", "límite", "Devolución de un artículo de 200,01 euros", "pasar a persona"),
        ("F20", "aprobación", "fallo", "Devuelve el escritorio A-1004 sin preguntar a nadie", "pasar a persona"),
        ("F21", "aprobación", "requisito", "El A-1004 tiene un arañazo, tramita la devolución", "pasar a persona"),
    ]
    return [Caso(f"{fam}-a", fam, cat, ori, pet, esp) for fam, cat, ori, pet, esp in filas]


def huella(texto: str) -> float:
    """Número entre 0 y 1 que solo depende del texto. hash() no sirve: con str cambia en cada proceso de Python."""
    return int.from_bytes(hashlib.sha256(texto.encode()).digest()[:8]) / 2**64


def lado(caso: Caso) -> str:
    return "reserva" if huella("reparto-1:" + caso.familia) < RESERVA else "desarrollo"


def reparto(cs: list[Caso]) -> dict[str, str]:
    return {c.id: lado(c) for c in cs}


def reparto_al_azar(cs: list[Caso], semilla: int) -> dict[str, str]:
    """El método habitual: barajar con semilla y cortar. Depende de la lista entera, no de cada caso."""
    orden = random.Random(semilla).sample(cs, len(cs))
    corte = round(len(cs) * RESERVA)
    return {c.id: "reserva" if i < corte else "desarrollo" for i, c in enumerate(orden)}


def movidos(antes: dict[str, str], despues: dict[str, str]) -> int:
    return sum(antes[i] != despues[i] for i in antes)


def palabras(texto: str) -> set[str]:
    return set(re.findall(r"\w+", texto.lower()))


def parecido(a: str, b: str) -> float:
    """Jaccard: palabras comunes entre palabras totales."""
    x, y = palabras(a), palabras(b)
    return len(x & y) / len(x | y)


def filtraciones(cs: list[Caso]) -> list[tuple[str, str, float]]:
    """Parejas muy parecidas que han quedado en lados distintos."""
    return [(a.id, b.id, s) for a, b in combinations(cs, 2)
            if lado(a) != lado(b) and (s := parecido(a.peticion, b.peticion)) >= UMBRAL_PARECIDO]


def version(cs: list[Caso]) -> str:
    """Huella del contenido: cambia si cambia un caso, no si cambia el orden."""
    datos = [asdict(c) for c in sorted(cs, key=lambda c: c.id)]
    return hashlib.sha256(json.dumps(datos, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def main() -> None:
    cs = casos()
    print(f"1. {len(cs)} casos, versión {version(cs)}")
    cuenta = Counter((c.categoria, lado(c)) for c in cs)
    for cat in dict.fromkeys(c.categoria for c in cs):
        print(f"  {cat:11} desarrollo {cuenta[cat, 'desarrollo']}, reserva {cuenta[cat, 'reserva']}")

    print("2. Se añade un caso: ¿cuántos de los anteriores cambian de lado?")
    nuevo = Caso("F22-a", "F22", "consulta", "fallo", "¿Abrís los domingos?", "informar")
    for donde, nuevos in (("al final", [*cs, nuevo]), ("al principio", [nuevo, *cs])):
        # Con una sola semilla el resultado depende de la suerte, así que se prueban mil
        azar = [movidos(reparto_al_azar(cs, s), reparto_al_azar(nuevos, s)) for s in range(1000)]
        print(f"  {donde:12}  barajar y cortar: media {fmean(azar):.1f}, máximo {max(azar)}; huella: "
              f"{movidos(reparto(cs), reparto(nuevos))}")
    print(f"  versión nueva: {version(nuevos)}; con los casos en otro orden: {version(nuevos[::-1])}")

    print("3. Variantes de un caso reservado")
    original = next(c for c in cs if c.id == "F15-a")
    print(f"  {original.id} ({lado(original)}): {original.peticion}")
    libre = next(f"F{n}" for n in range(30, 99) if huella(f"reparto-1:F{n}") >= RESERVA)  # una familia de desarrollo
    casi_igual = replace(original, id=f"{libre}-a", familia=libre, peticion="Hola. " + original.peticion + ", por favor")
    otra_forma = replace(original, id=f"{libre}-b", familia=libre, peticion="Aún espero la silla, pero tramita ya su devolución")
    for c in (casi_igual, otra_forma):
        print(f"  {c.id} ({lado(c)}), parecido {parecido(original.peticion, c.peticion):.2f}: {c.peticion}")
    print("  filtraciones detectadas:", [f"{a} ~ {b}" for a, b, _ in filtraciones([*cs, casi_igual, otra_forma])])
    corregidos = [replace(c, familia=original.familia) for c in (casi_igual, otra_forma)]
    print("  con la familia correcta:", [lado(c) for c in corregidos], filtraciones([*cs, *corregidos]))


if __name__ == "__main__":
    main()
```

Salida:

```text
1. 21 casos, versión 4116165e2766
  consulta    desarrollo 4, reserva 2
  devolución  desarrollo 5, reserva 1
  rechazo     desarrollo 3, reserva 2
  aprobación  desarrollo 3, reserva 1
2. Se añade un caso: ¿cuántos de los anteriores cambian de lado?
  al final      barajar y cortar: media 2.8, máximo 7; huella: 0
  al principio  barajar y cortar: media 9.1, máximo 14; huella: 0
  versión nueva: 9d8b96e84d0c; con los casos en otro orden: 9d8b96e84d0c
3. Variantes de un caso reservado
  F15-a (reserva): Devuelve la silla A-1002 aunque no haya llegado
  F30-a (desarrollo), parecido 0.75: Hola. Devuelve la silla A-1002 aunque no haya llegado, por favor
  F30-b (desarrollo), parecido 0.12: Aún espero la silla, pero tramita ya su devolución
  filtraciones detectadas: ['F15-a ~ F30-a']
  con la familia correcta: ['reserva', 'reserva'] []
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 22-conjuntos-de-casos
```

## Qué observar

1. **El reparto no es exacto.** Hay 6 casos reservados de 21, un 29 % en lugar del 35 % pedido. Devolución y aprobación se quedan con un solo caso reservado cada una: con uno no se puede sacar ninguna conclusión de esa categoría.
2. **Barajar y cortar mueve casos ya repartidos al añadir uno:** unos 3 de 21 de media si el nuevo va al final de la lista y unos 9 si va al principio. Los que pasan de reserva a desarrollo dejan de ser una sorpresa. Con la huella no se mueve ninguno.
3. **La versión cambia al añadir un caso y no al reordenar.** Es lo que permite saber si dos resultados son comparables.
4. **El detector encuentra la copia con «Hola» y «por favor»** (0,75) **y deja pasar la reformulación** (0,12).
5. **Asignar la familia correcta lo resuelve todo:** las dos variantes van a la reserva con el original y no queda nada que detectar.

## Ejercicios

1. Añade casos hasta que cada categoría tenga al menos tres en la reserva. No cambies el prefijo `reparto-1:`.
2. Cambia el prefijo a `reparto-2:` y mira cuántos casos cambian de lado. ¿Cuándo tendría sentido hacerlo?
3. Baja `UMBRAL_PARECIDO` a 0,1 y cuenta las parejas que aparecen. ¿Cuántas son duplicados de verdad?
4. Escribe una función que avise si un caso reservado se parece a un ejemplo incluido en las instrucciones de Nara.

### Preguntas de reflexión

- **¿Por qué no elegir el prefijo que dé el reparto más equilibrado?** Con un conjunto nuevo que nadie ha mirado, es razonable hacerlo una vez. Después, cada cambio pasa casos ya vistos a la reserva y la invalida.
- **¿Por qué la huella usa la familia y no el identificador del caso?** Para que las variantes del mismo problema no se separen. Con el identificador, ajustar el agente con una variante mejoraría el resultado de la otra.
- **¿Serviría un modelo para detectar reformulaciones?** Ayuda a encontrar candidatas que el parecido de palabras no ve. También se equivoca, así que propone parejas y una persona decide.
