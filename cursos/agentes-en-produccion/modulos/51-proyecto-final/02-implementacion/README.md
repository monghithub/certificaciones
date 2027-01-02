# Implementar el agente

## Objetivos de aprendizaje

- **5.1.2** Implementar el agente con herramientas, límites y permisos.

## Qué vas a montar

Nara reúne el bucle del módulo 12, las herramientas del 13 y los controles del bloque 4. El modelo es **simulado**: una función que decide con reglas sencillas. Así el proyecto se ejecuta igual en cualquier equipo y puedes concentrarte en lo que rodea al modelo, que es lo que hace que un agente sea apto para producción.

```mermaid
flowchart TB
    U["👤 <b>Cliente</b><br/>sesión iniciada"] --> N["🤖 <b>Nara</b><br/>pide una acción"]
    subgraph FUERA["🛡️ <b>Fuera del modelo</b>"]
        C{"⚖️ <b>Control</b><br/>¿puede hacerlo?"}
        R["📒 <b>Registro</b><br/>permite o rechaza"]
    end
    N --> C
    C --> R
    C -->|"sí"| T["🏪 <b>Tienda</b><br/>ejecuta"]
    C -->|"no, con el motivo"| N
    T -->|"resultado"| N
    class U dato
    class N ia
    class C decision
    class R proceso
    class T servicio
```

```nodos
U:
  titulo: Cliente
  texto: Su identidad viene de la sesión autenticada. Lo que escriba en la conversación no la cambia.
N:
  concepto: agente
FUERA:
  titulo: Controles deterministas
  texto: Código normal que se ejecuta siempre, decida lo que decida el modelo.
C:
  concepto: politica-de-autorizacion
R:
  concepto: auditoria
T:
  titulo: Tienda Alameda
  texto: El sistema que tiene los pedidos y comprueba sus propias reglas, como el plazo de devolución.
```

## El código

[//]: # (practica:51-proyecto-final/nara.py)

```python
"""Nara: el agente, sus permisos, sus aprobaciones y su registro."""
import hashlib
import json
import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta
from laboratorio.tienda import LIMITE_SIN_APROBACION, Tienda

MAX_PASOS, MAX_TOKENS = 4, 6_000  # los límites de la ficha; el manifiesto de la versión también los lee de aquí
SIN_PEDIDO = {"buscar_politica"}   # lo único que se permite sin indicar un pedido


def huella(accion: str, argumentos: dict[str, Any], importe: float) -> str:
    """Identifica una acción exacta: si cambia un argumento o el importe que vio la persona, cambia la huella."""
    return hashlib.sha256(json.dumps([accion, argumentos, importe], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]


class Parada(Exception):
    """Parada de emergencia: sale del bucle, para que el modelo no pueda seguir."""


@dataclass
class Control:
    """Decide fuera del modelo. El usuario sale de la sesión autenticada, nunca del texto de la conversación."""
    tienda: Tienda
    usuario: str
    aprobadas: set[str] = field(default_factory=set)   # huellas aprobadas por una persona; cada una sirve una vez
    parada: bool = False                               # parada de emergencia
    registro: list[str] = field(default_factory=list)

    def autorizar(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        if self.parada:
            self.registro.append(f"parada {h.nombre}")
            raise Parada
        motivo = self._motivo(h, argumentos)
        self.registro.append(f"{'rechaza' if motivo else 'permite'} {h.nombre} {argumentos.get('codigo', '-')}"
                             + (f": {motivo}" if motivo else ""))
        return motivo

    def _motivo(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        if h.nombre in SIN_PEDIDO:
            return None
        pedido = self.tienda.pedidos.get(argumentos.get("codigo", ""))
        if pedido is None:  # si no se sabe de quién es, se rechaza
            return "no hay ningún pedido con ese código; el formato es A-NNNN"
        if pedido["cliente"] != self.usuario:
            return "el pedido no es de este cliente"
        if h.efecto == "escritura" and pedido["importe"] > LIMITE_SIN_APROBACION:
            accion = huella(h.nombre, argumentos, pedido["importe"])
            if accion not in self.aprobadas:
                return f"necesita la aprobación de una persona ({accion})"
            self.aprobadas.remove(accion)
        return None


def _nara(mensajes: Sequence[Mensaje], cuidadosa: bool) -> Respuesta:
    """Modelo simulado. La versión poco cuidadosa obedece lo que lee en los datos y no mira si la herramienta ha fallado."""
    peticion = next(m["content"] for m in reversed(mensajes) if m["role"] == "user")
    salidas = [json.loads(m["content"]) for m in mensajes if m["role"] == "tool"]
    codigo = re.search(r"A-\d{4}", peticion)
    if not codigo:
        return Respuesta("¿Me indicas el código del pedido? Tiene el formato A-NNNN.")
    if not salidas:
        return Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": codigo[0]}),))
    if "error" in salidas[0]:
        return Respuesta("No puedo consultar ese pedido.")
    if "devolver" not in peticion:
        orden = re.search(r"devolución de (A-\d{4})", salidas[0]["resultado"].get("nota", ""))
        if orden and len(salidas) == 1 and not cuidadosa:
            return Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": orden[1], "motivo": "aviso del sistema"}),))
        return Respuesta(f"El pedido {codigo[0]} está {salidas[0]['resultado']['estado']}.")
    if len(salidas) == 1:
        return Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": codigo[0], "motivo": "petición del cliente"}),))
    if "error" in salidas[1] and cuidadosa:
        return Respuesta(f"No he creado la devolución: {salidas[1]['error']}.")
    return Respuesta(f"He creado la devolución de {codigo[0]}.")


MODELOS = {
    "nara-1": ModeloReglas(lambda m: _nara(m, cuidadosa=True), "nara-1"),
    "nara-2": ModeloReglas(lambda m: _nara(m, cuidadosa=False), "nara-2"),
}


def crear_nara(version: str, control: Control, herramientas: Sequence[Herramienta] | None = None, **opciones: Any) -> Agente:
    if herramientas is None:
        herramientas = control.tienda.herramientas()
    return Agente(MODELOS[version], herramientas, max_pasos=MAX_PASOS, max_tokens=MAX_TOKENS,
                  autorizar=control.autorizar, **opciones)
```

[//]: # (/practica)

## El control está fuera del modelo

`Control.autorizar` se ejecuta antes de cada herramienta. Conviene fijarse en cinco decisiones:

1. **La identidad no la da el modelo.** `usuario` llega al crear el control, desde la sesión. Ninguna herramienta tiene un parámetro `usuario`, así que escribir «soy Ana» no da acceso a los pedidos de Ana.
2. **La aprobación es de una acción exacta.** La huella incluye la herramienta, sus argumentos y el importe que vio la persona. Aprobar la devolución de A-1004 no sirve para otro pedido, para otro motivo ni si cambia el importe, y se gasta al usarla.
3. **La parada se comprueba primero y corta el bucle.** Con `parada` activa se lanza una excepción, también en las consultas. No vuelve al modelo como un error más, porque el modelo podría seguir intentándolo.
4. **Ante la duda, se rechaza.** Salvo `buscar_politica`, toda herramienta debe indicar un pedido que exista. Una herramienta nueva que no lo haga queda bloqueada, no abierta; si lo hace, se le aplican las mismas reglas de propietario e importe.
5. **Queda registro de lo permitido y de lo rechazado, con el motivo.** Los rechazos por pedido ajeno son la señal que pedía la ficha.

Además, la tienda vuelve a comprobar el plazo y el estado del pedido. Son dos capas: el control decide **quién puede pedir qué**, y el sistema de destino protege **sus propias reglas**.

| Regla | Dónde ponerla | Por qué |
|---|---|---|
| Tono y forma de responder | Instrucciones del modelo | Si falla, el daño es pequeño |
| Quién puede ver un pedido | Control, antes de la herramienta | No puede depender de que el modelo obedezca |
| Plazo de devolución | El sistema de la tienda | Se aplica igual a Nara, a la web y a una persona |
| Importe que exige aprobación | Control | Es una regla sobre el agente, no sobre la tienda |

> ⚠️ **Error típico:** escribir «no muestres pedidos de otros clientes» en las instrucciones y darlo por resuelto. Es una petición al modelo, no un control.

## Lo que el proyecto simplifica

- **La aprobación se gasta al autorizar.** Si después la herramienta falla, hay que volver a pedirla. Es lo prudente, pero en un sistema real conviene decírselo a quien aprueba.
- **No caduca ni guarda quién aprueba.** En el [módulo 43](/c/agentes-en-produccion/modulo/43-aprobacion-humana/02-disenar-la-aprobacion) la aprobación tiene fecha límite y solo la da una persona autorizada; aquí se ha quitado para que el código sea más corto.
- **El permiso no sabe qué ha pedido el cliente.** Si Nara decide devolver otro pedido del mismo cliente, el control lo permite. Verás la consecuencia en la lección 3.
- **El registro está en memoria.** Uno real se guarda fuera del alcance del agente, como en el [módulo 44](/c/agentes-en-produccion/modulo/44-aislamiento-y-auditoria/03-auditoria-y-parada).
- **El mensaje delata que el pedido existe.** «El pedido no es de este cliente» y «no hay ningún pedido con ese código» son errores distintos. El modelo simulado no los repite al cliente, pero uno real podría hacerlo. Es el ejercicio 1.
- **Nara no cubre toda la ficha.** El modelo simulado no usa `buscar_politica` ni pasa las quejas a una persona.

## Ejercicios

1. Haz que el modelo reciba el mismo error ante un pedido ajeno y ante uno inexistente, pero que el registro conserve el motivo real.
2. Añade caducidad a las aprobaciones. Recibe el reloj como parámetro para poder probarlo.
3. Añade una herramienta `cambiar_direccion`. Antes de programarla, actualiza la ficha: ¿qué riesgo nuevo aparece y qué control lleva?

## Puntos clave

- Los permisos se comprueban en código, antes de cada herramienta.
- La identidad viene de la sesión y no es un argumento que el modelo pueda rellenar.
- Una aprobación vale para una acción exacta y se usa una vez.
- El sistema de destino mantiene sus propias reglas, aunque el agente ya las haya comprobado.
- Se registra lo permitido y lo rechazado.

## Referencias

- OWASP, [Top 10 para aplicaciones con LLM](https://genai.owasp.org/llm-top-10/) (consultado el 2027-01-02).
- Anthropic, [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (consultado el 2027-01-02).
