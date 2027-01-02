# Práctica: Nara no puede ver los pedidos de otra persona

## Objetivos de aprendizaje

- **4.2.1** Separar el sujeto, que pone los derechos, del actor, que los usa.
- **4.2.2** Limitar por ámbito, por pedido, por importe y por tiempo.
- **4.2.3** Evaluar la política antes de cada acción y probarla por combinaciones.

## Qué vas a hacer

Escribirás una política y la conectarás al parámetro `autorizar` del agente. Un modelo **simulado** sigue un guion con las llamadas que se quieren probar, incluidas las que no deberían permitirse. El reloj es simulado para ver caducar un permiso a mitad de la ejecución.

[//]: # (practica:42-identidad-y-permisos)

```python
"""Una política de autorización que se evalúa antes de cada acción: quién, qué, sobre qué, cuánto y hasta cuándo."""
from collections.abc import Sequence
from dataclasses import dataclass, field, replace
from itertools import product
from typing import Any

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, ModeloGuion, Respuesta
from laboratorio.tienda import Tienda

# Cada herramienta exige un ámbito. La que no aparece aquí queda denegada.
AMBITO = {"consultar_pedido": "pedidos:leer", "buscar_politica": "politicas:leer", "crear_devolucion": "devoluciones:crear"}
NO_ES_TUYO = "no hay ningún pedido tuyo con ese código"


@dataclass(frozen=True)
class Concesion:
    """Lo que el servidor sabe de la sesión. Nada de esto sale del texto de la conversación ni lo decide el modelo."""
    sujeto: str               # el cliente en cuyo nombre se actúa
    actor: str                # quien actúa: el agente, con su propia identidad
    ambitos: frozenset[str]
    importe_maximo: float
    caduca: int               # segundos del reloj simulado


@dataclass
class Politica:
    tienda: Tienda
    concesion: Concesion
    ahora: int = 0
    registro: list[str] = field(default_factory=list)

    def decidir(self, herramienta: str, argumentos: dict[str, Any]) -> tuple[str, str | None]:
        """Devuelve (regla, motivo). Las reglas van de la más general a la más concreta; sin permiso expreso, se deniega."""
        c = self.concesion
        if self.ahora >= c.caduca:
            return "caducidad", "la sesión ha caducado; el cliente debe identificarse de nuevo"
        if AMBITO.get(herramienta) not in c.ambitos:
            return "ámbito", f"«{herramienta}» no está permitida en esta sesión"
        if herramienta != "buscar_politica":  # todo lo demás actúa sobre un pedido: si no se sabe cuál, se deniega
            pedido = self.tienda.pedidos.get(argumentos.get("codigo", ""))
            if pedido is None or pedido["cliente"] != c.sujeto:
                return "propietario", NO_ES_TUYO  # el mismo texto en los dos casos: no revela si el pedido existe
            if herramienta == "crear_devolucion" and pedido["importe"] > c.importe_maximo:
                return "importe", f"supera el límite de {c.importe_maximo:.0f} €"
        return "permitida", None

    def autorizar(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        regla, motivo = self.decidir(h.nombre, argumentos)
        self.registro.append(f"{self.concesion.sujeto} vía {self.concesion.actor} | {h.nombre} "
                             f"{argumentos.get('codigo', '-')} | {'PERMITE' if motivo is None else 'DENIEGA'} | {regla}")
        return motivo


TODO = frozenset(AMBITO.values())
SOLO_LECTURA = frozenset({"pedidos:leer", "politicas:leer"})


def conceder(sujeto: str, ambitos: frozenset[str] = TODO, duracion: int = 900) -> Concesion:
    return Concesion(sujeto, "agente:nara", ambitos, importe_maximo=200.0, caduca=duracion)


def atender(politica: Politica, llamadas: Sequence[tuple[str, str]], segundos_por_paso: int = 60) -> None:
    """El guion pide las llamadas que se quieren probar; la política decide cada una en el momento de ejecutarla."""
    guion = [Respuesta(llamadas=(Llamada(n, {"codigo": c} | ({"motivo": "no encaja"} if n == "crear_devolucion" else {})),))
             for n, c in llamadas]
    agente = Agente(ModeloGuion([*guion, Respuesta("Fin.")]), politica.tienda.herramientas(), autorizar=politica.autorizar)

    def pasa_el_tiempo(suceso: str, _: dict[str, Any]) -> None:
        if suceso == "herramienta":
            politica.ahora += segundos_por_paso
    agente.al_ocurrir = pasa_el_tiempo
    agente.ejecutar("…")
    for linea in politica.registro:
        print(f"  {linea}")


def main() -> None:
    print("1. Ana consulta su pedido, el de Luis y uno que no existe")
    atender(Politica(Tienda(), conceder("ana")),
            [("consultar_pedido", "A-1001"), ("consultar_pedido", "A-1003"), ("consultar_pedido", "A-9999")])

    print("2. Sesión de solo lectura que intenta devolver")
    atender(Politica(Tienda(), conceder("ana", SOLO_LECTURA)), [("crear_devolucion", "A-1001")])

    print("3. Marta devuelve un pedido de 310 €")
    atender(Politica(Tienda(), conceder("marta")), [("consultar_pedido", "A-1004"), ("crear_devolucion", "A-1004")])

    print("4. El permiso caduca a mitad de la ejecución (15 minutos; cada paso tarda 10)")
    atender(Politica(Tienda(), conceder("ana")),
            [("consultar_pedido", "A-1001"), ("consultar_pedido", "A-1002"), ("crear_devolucion", "A-1001")], 600)

    print("5. Todas las combinaciones de cliente, acción y pedido")
    tienda = Tienda()
    acciones = ("consultar_pedido", "crear_devolucion", "borrar_pedido")
    casos = list(product(("ana", "luis", "marta"), acciones, tienda.pedidos))
    permitidos = [c for c in casos if Politica(tienda, conceder(c[0])).decidir(c[1], {"codigo": c[2]})[1] is None]
    ajenos = [c for c in permitidos if tienda.pedidos[c[2]]["cliente"] != c[0]]
    print(f"  {len(casos)} casos, {len(permitidos)} permitidos, {len(ajenos)} sobre pedidos ajenos")
    for accion in acciones:
        print(f"  {accion}: {[f'{c[0]} {c[2]}' for c in permitidos if c[1] == accion]}")

    print("6. Autorizada no significa válida: las reglas de la tienda siguen decidiendo")
    politica = Politica(Tienda(), replace(conceder("luis"), caduca=60))
    devolver = next(h for h in politica.tienda.herramientas() if h.nombre == "crear_devolucion")
    llamada = Llamada("crear_devolucion", {"codigo": "A-1003", "motivo": "no encaja"})
    print(f"  política: {politica.decidir(devolver.nombre, llamada.argumentos)[0]}")
    print(f"  tienda: {Agente(ModeloGuion([]), [devolver], autorizar=politica.autorizar)._usar(llamada)}")


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Ana consulta su pedido, el de Luis y uno que no existe
  ana vía agente:nara | consultar_pedido A-1001 | PERMITE | permitida
  ana vía agente:nara | consultar_pedido A-1003 | DENIEGA | propietario
  ana vía agente:nara | consultar_pedido A-9999 | DENIEGA | propietario
2. Sesión de solo lectura que intenta devolver
  ana vía agente:nara | crear_devolucion A-1001 | DENIEGA | ámbito
3. Marta devuelve un pedido de 310 €
  marta vía agente:nara | consultar_pedido A-1004 | PERMITE | permitida
  marta vía agente:nara | crear_devolucion A-1004 | DENIEGA | importe
4. El permiso caduca a mitad de la ejecución (15 minutos; cada paso tarda 10)
  ana vía agente:nara | consultar_pedido A-1001 | PERMITE | permitida
  ana vía agente:nara | consultar_pedido A-1002 | PERMITE | permitida
  ana vía agente:nara | crear_devolucion A-1001 | DENIEGA | caducidad
5. Todas las combinaciones de cliente, acción y pedido
  36 casos, 7 permitidos, 0 sobre pedidos ajenos
  consultar_pedido: ['ana A-1001', 'ana A-1002', 'luis A-1003', 'marta A-1004']
  crear_devolucion: ['ana A-1001', 'ana A-1002', 'luis A-1003']
  borrar_pedido: []
6. Autorizada no significa válida: las reglas de la tienda siguen decidiendo
  política: permitida
  tienda: {'error': 'el pedido A-1003 se entregó hace 45 días; el plazo es de 30'}
```

[//]: # (/practica)

## Cómo ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 42-identidad-y-permisos
```

## Qué observar

1. **A-1003 y A-9999 reciben el mismo trato.** El pedido de Luis y uno inexistente caen en la regla `propietario`, con el mismo mensaje.
2. **La sesión de lectura no puede devolver**, aunque el pedido sea de Ana y cueste 45 €.
3. **Marta puede consultar A-1004, pero no devolverlo**: 310 € supera el límite. El módulo 43 le da una salida con aprobación.
4. **El permiso se pierde a mitad.** La tercera acción llega en el segundo 1200 y la concesión terminó en el 900.
5. **De 36 combinaciones se permiten 7** y ninguna es sobre un pedido ajeno. `borrar_pedido` no aparece en la política y se deniega siempre.
6. **Política y negocio son distintos:** Luis está autorizado, pero la tienda rechaza la devolución por el plazo.

## Ejercicios

1. Añade un límite acumulado: como mucho, 300 € en devoluciones por sujeto y día. ¿Dónde guardas la suma para que no se pierda entre sesiones?
2. Crea el ámbito `pedidos:leer_todos` para una persona del equipo de soporte. Modifica la regla `propietario` y comprueba con la prueba de combinaciones que los clientes no ganan nada.
3. Haz que `decidir` lance una excepción en un caso y comprueba qué hace `Agente`. Después, envuélvelo para que un error cuente como denegación.
4. El guion de la primera prueba usa códigos exactos. Escribe un caso en el que el cliente diga «soy Luis» y explica por qué el resultado no cambia.

## Preguntas de reflexión

**¿Por qué la concesión es inmutable (`frozen=True`)?** Para evitar que el código amplíe los permisos por descuido durante la ejecución: cambiar los derechos exige crear otra concesión, y eso lo hace la aplicación tras una comprobación. No es una barrera de seguridad. El código que corre en el mismo proceso puede asignar otra concesión a la política; frente a código no fiable hace falta aislarlo (módulo 44).

**¿Qué pasa si la API de pedidos no recibe la identidad de Ana?** Toda la protección queda en tu política. Funciona, pero un fallo en ella o una segunda vía de acceso lo expone todo. Es preferible que la API también filtre por cliente.

**¿Es útil el motivo que recibe el modelo?** Sí: le permite explicar al cliente qué hacer, como identificarse de nuevo. Debe decir lo necesario para continuar y nada sobre datos ajenos.

## Referencias

- [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693), apartado 4.1, sobre el actor.
- Documentación de Python, [`dataclasses`](https://docs.python.org/3/library/dataclasses.html).
