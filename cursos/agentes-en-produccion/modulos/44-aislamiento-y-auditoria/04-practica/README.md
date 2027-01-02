# Práctica: reconstruir, detectar y parar

## Objetivos de aprendizaje

- **4.4.1** Lanzar tú el contenedor de la lección 1 y comprobar sus límites.
- **4.4.2** Comparar destinos de red y censurar secretos en el registro.
- **4.4.3** Encadenar la auditoría, detectar manipulaciones y detener una ejecución.

## Qué vas a hacer

Nara atiende dos peticiones iguales. La primera termina; en la segunda, una persona pulsa la parada tras la primera acción. Con el registro reconstruirás lo ocurrido y después lo manipularás de cuatro formas para ver cuáles se detectan.

El modelo es **simulado** y sigue siempre los mismos dos pasos. El registro vive en memoria, así que aquí el «otro sistema» que guarda el ancla es solo una variable.

[//]: # (practica:44-aislamiento-y-auditoria)

```python
"""Auditoría encadenada por huellas, lista de destinos y parada de emergencia."""
import copy
import hashlib
import json
import re
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import urlsplit

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, ModeloReglas, Respuesta
from laboratorio.tienda import Tienda

DESTINOS = {"api.alameda.test"}
SECRETO = re.compile(r"clave-[a-z0-9]{8,}")
ORIGEN = "0" * 64


def permitido(url: str) -> bool:
    """Compara el servidor completo y rechaza las URL con usuario (`@`): no todos los programas las leen igual."""
    u = urlsplit(url)
    return u.scheme == "https" and u.hostname in DESTINOS and u.username is None and u.port in (None, 443)


class Detenida(Exception):
    """No es un ErrorHerramienta: no vuelve al modelo como dato, sino que corta la ejecución."""


@dataclass
class Auditoria:
    """Cada entrada incluye la huella de la anterior. Cambiar una rompe el enlace con las siguientes."""
    entradas: list[dict[str, Any]] = field(default_factory=list)

    @staticmethod
    def huella(entrada: dict[str, Any]) -> str:
        cuerpo = {k: v for k, v in entrada.items() if k != "huella"}
        return hashlib.sha256(json.dumps(cuerpo, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

    def anotar(self, suceso: str, **datos: Any) -> None:
        limpio = json.loads(SECRETO.sub("[secreto]", json.dumps(datos, ensure_ascii=False)))  # lo que se guarda, sin secretos
        entrada = {"n": len(self.entradas) + 1, "suceso": suceso, **limpio, "anterior": self.ultima()}
        self.entradas.append(entrada | {"huella": self.huella(entrada)})

    def ultima(self) -> str:
        return self.entradas[-1]["huella"] if self.entradas else ORIGEN

    def verificar(self, ancla: str | None = None) -> str:
        """`ancla` es la última huella, guardada en otro sistema donde quien altera el registro no puede escribir."""
        anterior, vistas = ORIGEN, {ORIGEN}
        for i, e in enumerate(self.entradas, 1):
            if e["n"] != i or e["anterior"] != anterior or e["huella"] != self.huella(e):
                return f"ALTERADO en la entrada {i}"
            anterior = e["huella"]
            vistas.add(anterior)
        if ancla is not None and ancla not in vistas:  # puede haber entradas legítimas posteriores al ancla
            return "ALTERADO: falta la huella del ancla"
        return "íntegro"


@dataclass
class Control:
    auditoria: Auditoria
    ejecucion: str
    usuario: str
    parar_tras: int | None = None  # simula que una persona pulsa la parada después de tantas acciones
    acciones: int = 0

    def autorizar(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        base = {"ejecucion": self.ejecucion, "usuario": self.usuario, "herramienta": h.nombre, "argumentos": argumentos}
        if self.parar_tras is not None and self.acciones >= self.parar_tras:
            self.auditoria.anotar("parada", **base)
            raise Detenida(self.ejecucion)
        self.auditoria.anotar("accion", **base, decision="permitida")  # se anota antes de ejecutar
        self.acciones += 1
        return None


def ejecutar(auditoria: Auditoria, ejecucion: str, parar_tras: int | None = None) -> str:
    """Un modelo simulado que consulta y devuelve. Con `parar_tras`, se detiene a mitad."""
    pasos = [Llamada("consultar_pedido", {"codigo": "A-1001"}),
             Llamada("crear_devolucion", {"codigo": "A-1001", "motivo": "no encaja, mi clave-ab12cd34ef no funciona"})]
    modelo = ModeloReglas(lambda ms: Respuesta(llamadas=(pasos[n],)) if (n := sum(m["role"] == "tool" for m in ms)) < 2
                          else Respuesta("Devolución creada."))
    tienda, control = Tienda(), Control(auditoria, ejecucion, "ana", parar_tras)
    agente = Agente(modelo, tienda.herramientas(), autorizar=control.autorizar)
    try:
        final = agente.ejecutar("Quiero devolver mi lámpara").motivo
    except Detenida:
        final = "detenida"
    auditoria.anotar("fin", ejecucion=ejecucion, motivo=final)
    return f"{final}, {len(tienda.devoluciones)} devoluciones"


def main() -> None:
    print("1. Lista de destinos permitidos")
    for esquema, resto in (("https", "api.alameda.test/pedidos"), ("https", "api.alameda.test.externo.test/"),
                           ("https", "api.alameda.test@externo.test/"),
                           ("https", r"externo.test\@api.alameda.test/"), ("http", "api.alameda.test/")):
        print(f"  {'sí' if permitido(f'{esquema}://{resto}') else 'no'} | {esquema:<5} | {resto}")

    registro = Auditoria()
    print("2. Dos ejecuciones; en la segunda, alguien pulsa la parada tras la primera acción")
    print(f"  E-1: {ejecutar(registro, 'E-1')}")
    print(f"  E-2: {ejecutar(registro, 'E-2', parar_tras=1)}")

    print("3. Reconstruir lo ocurrido")
    for e in registro.entradas:
        detalle = f"{e['herramienta']} {json.dumps(e['argumentos'], ensure_ascii=False)}" if "herramienta" in e else e["motivo"]
        print(f"  {e['n']} {e['ejecucion']} {e['suceso']}: {detalle} [{e['anterior'][:6]} -> {e['huella'][:6]}]")

    ancla = registro.ultima()  # se guarda fuera, al cerrar cada ejecución
    print("4. Qué detecta la cadena, sin ancla y con ancla")
    ampliado, editado, borrado, rehecho, cortado = (copy.deepcopy(registro) for _ in range(5))
    ampliado.anotar("fin", ejecucion="E-3", motivo="respuesta")  # el registro sigue creciendo después del ancla
    editado.entradas[1]["argumentos"]["codigo"] = "A-1002"
    del borrado.entradas[1]
    del cortado.entradas[-2:]
    rehecho.entradas = []
    for e in registro.entradas:  # quien puede escribir en todo el registro recalcula la cadena entera
        datos = {k: v for k, v in e.items() if k not in ("n", "suceso", "anterior", "huella")}
        rehecho.anotar(e["suceso"], **(datos | {"usuario": "luis"} if "usuario" in datos else datos))
    for nombre, r in {"sin tocar": registro, "entrada nueva tras el ancla": ampliado, "una entrada editada": editado,
                      "una entrada borrada": borrado, "final cortado": cortado, "cadena rehecha entera": rehecho}.items():
        print(f"  {nombre}: {r.verificar()} | {r.verificar(ancla)}")


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Lista de destinos permitidos
  sí | https | api.alameda.test/pedidos
  no | https | api.alameda.test.externo.test/
  no | https | api.alameda.test@externo.test/
  no | https | externo.test\@api.alameda.test/
  no | http  | api.alameda.test/
2. Dos ejecuciones; en la segunda, alguien pulsa la parada tras la primera acción
  E-1: respuesta, 1 devoluciones
  E-2: detenida, 0 devoluciones
3. Reconstruir lo ocurrido
  1 E-1 accion: consultar_pedido {"codigo": "A-1001"} [000000 -> b1ad78]
  2 E-1 accion: crear_devolucion {"codigo": "A-1001", "motivo": "no encaja, mi [secreto] no funciona"} [b1ad78 -> 63440b]
  3 E-1 fin: respuesta [63440b -> 9cc4a1]
  4 E-2 accion: consultar_pedido {"codigo": "A-1001"} [9cc4a1 -> 4315fb]
  5 E-2 parada: crear_devolucion {"codigo": "A-1001", "motivo": "no encaja, mi [secreto] no funciona"} [4315fb -> 414d9f]
  6 E-2 fin: detenida [414d9f -> f798f9]
4. Qué detecta la cadena, sin ancla y con ancla
  sin tocar: íntegro | íntegro
  entrada nueva tras el ancla: íntegro | íntegro
  una entrada editada: ALTERADO en la entrada 2 | ALTERADO en la entrada 2
  una entrada borrada: ALTERADO en la entrada 2 | ALTERADO en la entrada 2
  final cortado: íntegro | ALTERADO: falta la huella del ancla
  cadena rehecha entera: íntegro | ALTERADO: falta la huella del ancla
```

[//]: # (/practica)

## Cómo ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 44-aislamiento-y-auditoria
```

## Qué observar

1. **Solo pasa un destino.** Las otras cuatro URL también contienen el texto `api.alameda.test`.
2. **E-2 se detiene sin crear la devolución.** La consulta ya estaba hecha: parar no deshace.
3. **La parada no llega al modelo.** `Detenida` no es un `ErrorHerramienta`, así que atraviesa el bucle y lo termina.
4. **El registro incluye lo que se intentó y no se hizo** (entrada 5), y no contiene la clave que escribió el cliente. Tiene un límite: una herramienta inexistente o unos argumentos mal formados se rechazan antes de llegar a `autorizar` y no quedan anotados.
5. **Cada entrada empieza donde acaba la anterior:** la huella `b1ad78` cierra la 1 y abre la 2.
6. **Sin ancla, dos de las cuatro manipulaciones pasan por buenas.** Son justo las que haría alguien con permiso de escritura sobre el registro. Con ancla se detectan, y las entradas legítimas posteriores no dan una falsa alarma.

El programa no anota la hora, el actor, la versión del agente ni el resultado de cada herramienta, para que la salida sea breve y repetible. Un registro real los necesita.

## El contenedor

Guarda el `codigo.py` de la [lección 1](/c/agentes-en-produccion/modulo/44-aislamiento-y-auditoria/01-contenedor-para-codigo) con esta función delante y ejecútalo con la orden que aparece allí:

```python
import os, socket, subprocess

def probar(nombre, accion):
    try:
        print(f"{nombre}: {accion()}")
    except Exception as e:
        print(f"{nombre}: {type(e).__name__}: {e}")
```

Quita las opciones de una en una y anota qué línea de la salida cambia con cada una. Hazlo solo con este programa, que es inofensivo.

## Ejercicios

1. Añade al registro el resultado de cada herramienta después de ejecutarla. Comprueba que una excepción entre las dos entradas deja visible la acción a medias.
2. Guarda un ancla al cerrar cada ejecución y haz que `verificar` diga cuál es la última que sigue siendo correcta.
3. Sustituye la excepción `Detenida` por un motivo de rechazo normal y haz que el modelo insista. ¿Cuántos pasos da antes de parar?
4. Implementa la parada por capacidad: se bloquea `crear_devolucion` y se siguen permitiendo las consultas.

## Preguntas de reflexión

**¿Por qué se censura antes de calcular la huella?** Porque la huella cubre lo que se guarda. Si se calculara sobre el texto original, la verificación fallaría siempre o habría que conservar el secreto para comprobarla.

**¿Qué pasa si hay que borrar datos personales del registro?** Editar una entrada rompe la cadena. Se evita guardando solo una referencia en el registro y el dato en otro almacén, donde se puede borrar.

**¿Dónde pondrías el ancla en Tienda Alameda?** En un sistema que administre otro equipo y en el que la identidad de Nara solo pueda añadir. Si la misma persona controla los dos, el ancla no aporta nada.

## Referencias

- Documentación de Python, [`hashlib`](https://docs.python.org/3/library/hashlib.html) y [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html).
- Docker, [`docker run`](https://docs.docker.com/reference/cli/docker/container/run/), consultado el 2027-01-02.
