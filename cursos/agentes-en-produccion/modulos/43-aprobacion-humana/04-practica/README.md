# Práctica: una aprobación que solo vale para lo que se vio

## Objetivos de aprendizaje

- **4.3.1** Aplicar el umbral de 200 € a las escrituras de Nara.
- **4.3.2** Ligar la aprobación a la huella de la acción, con caducidad y un solo uso.
- **4.3.3** Comparar el volumen de revisiones y medir la atención.

## Qué vas a hacer

Marta quiere devolver su escritorio (A-1004, 310 €). Nara no puede hacerlo sola: el control crea una solicitud, Olga la aprueba y la acción se ejecuta una vez. Después intentarás aprovechar esa aprobación para otra cosa. El modelo es **simulado** y el reloj también.

Las secciones 5 y 6 usan datos **inventados**: un día de 400 acciones generado con semilla y un registro breve de dos revisoras. Sirven para practicar el cálculo, no para sacar conclusiones sobre personas.

[//]: # (practica:43-aprobacion-humana)

```python
"""Una aprobación ligada a la acción exacta, que caduca y sirve una sola vez. Y cuánto trabajo da cada criterio."""
import hashlib
import json
import random
from dataclasses import dataclass, field
from statistics import median
from typing import Any

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, ModeloGuion, Respuesta
from laboratorio.tienda import LIMITE_SIN_APROBACION, Tienda

VALIDEZ = 15  # minutos del reloj simulado
REVISORES = {"olga", "rita"}


@dataclass
class Solicitud:
    accion: dict[str, Any]  # lo que se ejecutará, con los datos del pedido leídos del sistema
    creada: int
    aprobada_por: str | None = None
    usada: bool = False


@dataclass
class Aprobaciones:
    tienda: Tienda
    usuario: str
    ahora: int = 0
    solicitudes: dict[str, Solicitud] = field(default_factory=dict)

    def accion(self, h: Herramienta, argumentos: dict[str, Any]) -> dict[str, Any]:
        pedido = self.tienda.pedidos[argumentos["codigo"]]
        return {"herramienta": h.nombre, "argumentos": argumentos, "cliente": self.usuario, "importe": pedido["importe"]}

    @staticmethod
    def huella(accion: dict[str, Any]) -> str:
        """sort_keys fija el orden: la misma acción da la misma huella, y cualquier cambio da otra."""
        return hashlib.sha256(json.dumps(accion, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]

    def autorizar(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        pedido = self.tienda.pedidos.get(argumentos.get("codigo", ""))
        if "codigo" in argumentos and (pedido is None or pedido["cliente"] != self.usuario):
            return "no hay ningún pedido tuyo con ese código"  # primero el permiso (módulo 42): lo ajeno no se pregunta
        if h.efecto != "escritura" or pedido is None or pedido["importe"] <= LIMITE_SIN_APROBACION:
            return None
        accion = self.accion(h, argumentos)
        huella = self.huella(accion)  # se recalcula al ejecutar, con el estado de este momento
        s = self.solicitudes.get(huella)
        if s is None or s.usada or self.ahora - s.creada >= VALIDEZ:
            estado = "nueva" if s is None else "ya usada" if s.usada else "caducada"
            self.solicitudes[huella] = Solicitud(accion, self.ahora)
            return f"pendiente de aprobación {huella} ({estado})"
        if s.aprobada_por is None:
            return f"pendiente de aprobación {huella} (sin respuesta)"
        s.usada = True  # se marca antes de ejecutar; con varios procesos, comprobar y marcar va en una operación atómica
        return None

    def aprobar(self, huella: str, persona: str) -> str:
        s = self.solicitudes[huella]
        if persona not in REVISORES or persona == self.usuario:  # tampoco una revisora que sea la clienta
            return f"{persona} no puede aprobar"
        if s.usada or self.ahora - s.creada >= VALIDEZ:
            return "caducada o ya usada"
        s.aprobada_por = persona
        return f"aprobada por {persona}"


def pedir(a: Aprobaciones, codigo: str, motivo: str) -> str:
    """Nara intenta la devolución. Se devuelve lo que recibe el modelo simulado."""
    guion = ModeloGuion([Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": codigo, "motivo": motivo}),)),
                         Respuesta("Fin.")])
    r = Agente(guion, a.tienda.herramientas(), autorizar=a.autorizar).ejecutar("…")
    return r.mensajes[-2]["content"]


def volumen() -> None:
    """Un día inventado de 400 acciones: cuántas llegan a una persona según el criterio."""
    azar = random.Random(7)
    dia = [(azar.random() < 0.15, round(azar.lognormvariate(4, 0.9), 2)) for _ in range(400)]  # (escribe, importe)
    criterios = {"todas las acciones": lambda e, i: True, "todas las escrituras": lambda e, i: e,
                 "escrituras de más de 200 €": lambda e, i: e and i > LIMITE_SIN_APROBACION}
    total = sum(i for e, i in dia if e)
    for nombre, criterio in criterios.items():
        revisadas = [(e, i) for e, i in dia if criterio(e, i)]
        cubierto = sum(i for e, i in revisadas if e) / total
        print(f"  {nombre}: {len(revisadas)} revisiones, {cubierto:.0%} del importe devuelto")


def supervision() -> None:
    """Registro inventado de dos revisoras: (segundos, aprobó, era un control que había que rechazar)."""
    registros = {"olga": [(48, True, False), (95, False, True), (62, True, False), (71, False, False), (80, False, True)],
                 "rita": [(3, True, False), (2, True, True), (4, True, False), (2, True, False), (3, True, True)]}
    for persona, filas in registros.items():
        controles = [aprobo for _, aprobo, control in filas if control]
        print(f"  {persona}: aprueba {sum(a for _, a, _ in filas) / len(filas):.0%}, mediana {median(s for s, _, _ in filas)} s, "
              f"detecta {controles.count(False)} de {len(controles)} controles")


def main() -> None:
    a = Aprobaciones(Tienda(), "marta")
    print("1. Marta devuelve el escritorio (A-1004, 310 €)")
    print(f"  {pedir(a, 'A-1004', 'no encaja')}")
    huella, s = next(iter(a.solicitudes.items()))
    print(f"  la persona ve: {json.dumps(s.accion, ensure_ascii=False)}")
    print(f"  marta: {a.aprobar(huella, 'marta')} · olga: {a.aprobar(huella, 'olga')}")
    print("2. Con la aprobación de «no encaja», Nara envía otro motivo")
    print(f"  {pedir(a, 'A-1004', 'llegó roto')}")
    print("3. La acción aprobada se ejecuta una vez")
    print(f"  {pedir(a, 'A-1004', 'no encaja')}")
    print(f"  {pedir(a, 'A-1004', 'no encaja')}")

    print("4. Aprobada, pero se ejecuta 20 minutos después")
    b = Aprobaciones(Tienda(), "marta")
    pedir(b, "A-1004", "no encaja")
    b.aprobar(next(iter(b.solicitudes)), "olga")
    b.ahora = 20
    print(f"  {pedir(b, 'A-1004', 'no encaja')}")

    print("5. Cuántas revisiones pide cada criterio")
    volumen()
    print("6. Cómo revisan dos personas")
    supervision()


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Marta devuelve el escritorio (A-1004, 310 €)
  {"error": "acción no autorizada: pendiente de aprobación 9dfd044bd2304ac4 (nueva)"}
  la persona ve: {"herramienta": "crear_devolucion", "argumentos": {"codigo": "A-1004", "motivo": "no encaja"}, "cliente": "marta", "importe": 310.0}
  marta: marta no puede aprobar · olga: aprobada por olga
2. Con la aprobación de «no encaja», Nara envía otro motivo
  {"error": "acción no autorizada: pendiente de aprobación 2fcaca36176ff022 (nueva)"}
3. La acción aprobada se ejecuta una vez
  {"resultado": {"id": "DEV-001", "pedido": "A-1004", "importe": 310.0, "motivo": "no encaja"}}
  {"error": "acción no autorizada: pendiente de aprobación 9dfd044bd2304ac4 (ya usada)"}
4. Aprobada, pero se ejecuta 20 minutos después
  {"error": "acción no autorizada: pendiente de aprobación 9dfd044bd2304ac4 (caducada)"}
5. Cuántas revisiones pide cada criterio
  todas las acciones: 400 revisiones, 100% del importe devuelto
  todas las escrituras: 76 revisiones, 100% del importe devuelto
  escrituras de más de 200 €: 4 revisiones, 22% del importe devuelto
6. Cómo revisan dos personas
  olga: aprueba 40%, mediana 71 s, detecta 2 de 2 controles
  rita: aprueba 100%, mediana 3 s, detecta 0 de 2 controles
```

[//]: # (/practica)

## Cómo ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 43-aprobacion-humana
```

## Qué observar

1. **La persona ve la acción, no un resumen del modelo.** El importe sale de la tienda.
2. **Marta no puede aprobarse a sí misma.** Solo valen las revisoras, y tampoco una revisora cuando la clienta es ella. En la práctica el nombre es un texto; en un sistema real sale de la sesión de quien revisa.
3. **El permiso va antes.** El control rechaza los pedidos ajenos sin crear solicitud. Es una versión mínima de la política del módulo 42.
4. **Otro motivo, otra huella.** La aprobación de «no encaja» no sirve para «llegó roto»; se crea una solicitud nueva.
5. **Un solo uso.** El segundo intento recibe «ya usada», aunque la herramienta es idempotente y no habría duplicado la devolución. Son dos protecciones distintas.
6. **A los 20 minutos ya no vale**, aunque esté aprobada y nada haya cambiado.
7. **El umbral reduce 400 revisiones a 4**, a cambio de ver antes solo el 22 % del importe devuelto.

## Ejercicios

1. Cambia el importe de A-1004 en la tienda después de aprobar y antes de ejecutar. ¿Qué respuesta recibe Nara? ¿Qué pasaría si la huella solo incluyera los argumentos?
2. Haz que las devoluciones de más de 1000 € necesiten a dos revisoras distintas.
3. Prueba umbrales de 50, 100 y 200 € en `volumen` y haz una tabla de revisiones e importe cubierto. ¿Cuál elegirías con una hora diaria de revisión?
4. El motivo lo escribe el cliente. Cambia la presentación para que quede claro que es texto ajeno y elimina los caracteres de control.

## Preguntas de reflexión

**¿Por qué se recalcula la huella al ejecutar y no se acepta la que envía el modelo?** Porque el modelo podría presentar la huella de una acción aprobada junto con argumentos distintos. El control solo se fía de lo que calcula.

**¿Qué ocurre si el proceso se cae después de marcar la aprobación como usada y antes de ejecutar?** La devolución no se hace y hay que pedir otra aprobación. Es el lado seguro del fallo. Un registro del intento permite saber qué pasó.

**¿Despedirías a Rita?** Los datos no lo permiten: son cinco filas inventadas y dos controles. Y si fueran reales, lo primero sería mirar cuántas solicitudes recibe y qué ve en la pantalla.

## Referencias

- Documentación de Python, [`hashlib`](https://docs.python.org/3/library/hashlib.html) y [`json`](https://docs.python.org/3/library/json.html).
- OWASP, [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), consultado el 2027-01-02.
