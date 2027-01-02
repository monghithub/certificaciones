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
