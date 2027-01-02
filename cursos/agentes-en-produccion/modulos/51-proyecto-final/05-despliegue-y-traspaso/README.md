# Desplegar y traspasar

## Objetivos de aprendizaje

- **5.1.5** Preparar el despliegue, la reversión y el traspaso.

## Una versión es todo lo que cambia el comportamiento

Cambiar una frase de las instrucciones puede alterar tanto a Nara como cambiar de modelo. Por eso el **manifiesto** reúne modelo, instrucciones, herramientas y límites, y la versión es la huella del conjunto. Si alguien toca la descripción de una herramienta, la versión cambia, aunque el código sea el mismo.

```mermaid
flowchart LR
    M["📦 <b>Manifiesto</b><br/>versión única"] --> P{"🚦 <b>Puerta</b>"}
    P -->|"pasa"| C["🐤 <b>Canario</b><br/>10 % de usuarios"]
    C -->|"sin diferencia relevante"| T["🌍 <b>Todo el tráfico</b>"]
    C -->|"falla más"| R["⏪ <b>Reversión</b><br/>automática"]
    R -->|"caso nuevo"| E["🧪 <b>Conjunto de casos</b>"]
    E --> P
    class M,E dato
    class P decision
    class C proceso
    class T accion
    class R aviso
```

```nodos
M:
  concepto: version-del-agente
P:
  concepto: puerta-de-calidad
C:
  concepto: canario
T:
  titulo: Todo el tráfico
  texto: Se llega por pasos. La versión anterior se conserva lista para volver.
R:
  concepto: reversion
E:
  concepto: conjunto-de-casos
```

## El código

[//]: # (practica:51-proyecto-final/despliegue.py)

```python
"""Manifiesto de versión y canario con reversión automática."""
import hashlib
import json
from typing import Any

from evaluacion import CASOS, evaluar
from laboratorio.agente import INSTRUCCIONES
from laboratorio.tienda import Tienda
from nara import MAX_PASOS, MAX_TOKENS


def manifiesto(modelo: str) -> dict[str, Any]:
    """Todo lo que cambia el comportamiento, junto. La versión es la huella del conjunto."""
    partes = {"modelo": modelo, "instrucciones": INSTRUCCIONES, "max_pasos": MAX_PASOS, "max_tokens": MAX_TOKENS,
              "herramientas": [h.esquema() for h in Tienda().herramientas()]}
    return {"modelo": modelo, "version": hashlib.sha256(json.dumps(partes, sort_keys=True).encode()).hexdigest()[:8]}


def en_canario(usuario: str, porcentaje: int) -> bool:
    """Reparto estable: el mismo usuario ve la misma versión durante todo el despliegue."""
    return int(hashlib.sha256(usuario.encode()).hexdigest(), 16) % 100 < porcentaje


def canario(actual: str, candidata: str, peticiones: int = 2_000, porcentaje: int = 10, minimo: int = 50,
            margen: float = 0.05) -> None:
    """Revierte si la candidata falla más que la actual en más de `margen`, con al menos `minimo` peticiones en cada una."""
    total, fallos = {actual: 0, candidata: 0}, {actual: 0, candidata: 0}
    for i in range(peticiones):
        version = candidata if en_canario(f"usuario-{i}", porcentaje) else actual
        total[version] += 1
        fallos[version] += bool(evaluar(version, CASOS[i % len(CASOS)]))
        if min(total.values()) >= minimo:
            tasas = {v: fallos[v] / total[v] for v in total}
            if tasas[candidata] - tasas[actual] > margen:
                print(f"{candidata}: REVERTIDA tras {i + 1} peticiones; {total[candidata]} en canario, "
                      f"{tasas[candidata]:.0%} de fallos frente a {tasas[actual]:.0%}")
                return
    if min(total.values()) < minimo:  # sin datos no se decide: no haber visto fallos no es haber acertado
        print(f"{candidata}: no se amplía; faltan datos ({total[candidata]} peticiones en canario, "
              f"{total[actual]} en la actual)")
        return
    print(f"{candidata}: se puede ampliar; {total[candidata]} peticiones en canario, {fallos[candidata]} fallos")


def informe() -> None:
    print("== 3. Versión y canario")
    for modelo in ("nara-1", "nara-2"):
        print(f"manifiesto: {manifiesto(modelo)}")
    canario("nara-1", "nara-2")
```

[//]: # (/practica)

## El resultado

[//]: # (practica:51-proyecto-final/salida-3)

```text
== 3. Versión y canario
manifiesto: {'modelo': 'nara-1', 'version': '86c613d1'}
manifiesto: {'modelo': 'nara-2', 'version': 'ea90ba00'}
nara-2: REVERTIDA tras 469 peticiones; 50 en canario, 44% de fallos frente a 0%
```

[//]: # (/practica)

## El canario

`nara-2` no habría pasado la puerta. Aquí la desplegamos a propósito, para comprobar que la segunda barrera funciona.

- **El reparto es estable.** Depende de la huella del usuario, así que nadie salta de una versión a otra entre dos mensajes.
- **Hay un mínimo de 50 peticiones** antes de decidir. Con tres peticiones y un fallo, la tasa sería del 33 % y no significaría casi nada. Si no se llega al mínimo, la versión no se amplía: faltan datos.
- **Se compara con la versión actual en el mismo periodo.** Si el servicio de pedidos se cae, fallan las dos y no se culpa a la nueva.

Con un 10 % del tráfico, llegar a 50 peticiones en canario ha costado 469 en total. Es el precio de limitar el daño: menos usuarios afectados, pero más tiempo hasta decidir.

Tres avisos sobre esta simulación. En producción **no tienes el resultado esperado** de cada petición, como aquí; usarás señales indirectas, como anuncios de devoluciones que no existen, quejas o traspasos a una persona. Y el margen de 5 puntos con 50 peticiones detecta una diferencia enorme, como esta, pero una pequeña exige muchas más (módulo 24). Por último, el programa mira la diferencia después de cada petición: cuantas más veces se mira, más fácil es revertir por azar una versión que no es peor. El canario del [módulo 34](/c/agentes-en-produccion/modulo/34-despliegue/03-revertir) lo evita: revisa menos veces y exige que la diferencia supere el azar.

| Situación | Qué hacer |
|---|---|
| Poco tráfico | Sombra o más casos; un canario tardaría demasiado |
| El cambio afecta a escrituras | Sombra sin ejecutar las escrituras y, después, canario pequeño |
| Fallo de seguridad en canario | Revertir con el primero, sin esperar al mínimo |
| Cambio del formato de los datos | Comprobar antes que la versión anterior sigue entendiéndolos |

## El traspaso

Un agente está en producción cuando otra persona puede operarlo sin llamarte. El **traspaso** entrega:

- [ ] La ficha, al día, con su responsable.
- [ ] El manifiesto desplegado y el anterior, y la orden para revertir, **ya probada**.
- [ ] Dónde se ven las trazas, los rechazos y el coste por tarea resuelta.
- [ ] Qué alertas hay, qué significan y qué se hace con cada una.
- [ ] Cómo se activa la parada de emergencia y quién puede hacerlo.
- [ ] Quién aprueba las devoluciones altas y qué pasa si no está.
- [ ] Cómo se convierte un fallo en un caso nuevo.
- [ ] Qué limitaciones conocidas quedan, como los huecos de las trazas de la lección 4.

La mejor prueba es pedir a quien recibe el agente que haga una reversión y una parada siguiendo solo el documento. Donde se atasque, falta algo.

> ⚠️ **Error típico:** ocultar las limitaciones para que el traspaso parezca más limpio. Las descubrirá la persona de guardia, de madrugada.

## Ejecuta el proyecto completo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 51-proyecto-final
```

`main.py` llama, por orden, a la evaluación, al ensayo y al despliegue. El código completo está en `practicas/51-proyecto-final/`. Si lo cambias para hacer un ejercicio, `ejecutar.sh` marca `FALLO` y enseña en qué difiere la salida: es lo esperado.

## Ejercicios

1. Haz que un fallo en un caso de seguridad revierta el canario de inmediato.
2. Cambia una palabra de `INSTRUCCIONES`, en `practicas/comun/laboratorio/agente.py`, y comprueba que cambia la versión.
3. Sustituye el modelo simulado por `ModeloOllama` y pasa los nueve casos varias veces. `ejecutar.sh` trabaja sin red: escribe un `real.py` y lánzalo con `practicas/con-ollama.sh 51-proyecto-final`. ¿Cuáles cambian de resultado? ¿Sigue sirviendo el evaluador de texto?
4. Escribe la ficha y ocho o diez casos para un agente de tu trabajo. Elige uno de solo lectura para empezar.

### Preguntas de reflexión

- **¿Por qué no basta con el canario, sin la puerta?** Porque los primeros afectados serían clientes reales. La puerta detecta lo conocido antes de exponer a nadie.
- **¿Y con la puerta, sin el canario?** Los casos solo cubren lo que se te ocurrió. El tráfico real trae lo demás.

## Puntos clave

- La versión incluye modelo, instrucciones, herramientas y límites.
- El canario reparte por usuario, espera un mínimo de datos y compara con la versión actual.
- La reversión se prueba antes de necesitarla.
- En producción no hay resultado esperado: se vigilan señales indirectas.
- El traspaso incluye las limitaciones conocidas.

## Referencias

- Google, [Canarying Releases](https://sre.google/workbook/canarying-releases/), en *The Site Reliability Workbook*.
- Google, [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/), en *Site Reliability Engineering*.
