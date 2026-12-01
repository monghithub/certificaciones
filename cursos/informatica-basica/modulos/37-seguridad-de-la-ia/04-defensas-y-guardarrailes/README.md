# Defensas y guardarraíles

## Objetivos de aprendizaje

- **4.1** Combinar defensas en capas.
- **4.2** Explicar qué es un guardarraíl y dónde se coloca.
- **4.3** Tratar la salida del modelo como no fiable.
- **4.4** Limitar el consumo.

## Defensa en capas

Ninguna medida basta por sí sola. Las que no dependen del modelo son las más sólidas, porque son **deterministas**.

```mermaid
flowchart LR
    E["<b>Entrada</b>"]
    GI["<b>Guardarraíl de entrada</b>"]
    M["<b>Modelo</b>"]
    GS["<b>Guardarraíl de salida</b>"]
    V["<b>Validación</b><br/>esquema y permisos"]
    A["<b>Acción o respuesta</b>"]
    E --> GI
    GI --> M
    M --> GS
    GS --> V
    V --> A
    class E dato
    class GI,GS proceso
    class M idea
    class V decision
    class A accion
    class V foco
```

```nodos
E:
  titulo: Entrada
  texto: Mensaje del usuario, documentos recuperados y resultados de herramientas. Todo es no fiable.
GI:
  concepto: guardarrail
M:
  titulo: Modelo
  texto: Probabilístico. No se le confía una decisión de seguridad.
GS:
  concepto: guardarrail
V:
  titulo: Validación determinista
  texto: Código que comprueba esquema, permisos y límites. Es la capa que no se puede convencer con palabras.
A:
  titulo: Acción o respuesta
  texto: Solo llega aquí lo que ha pasado los controles.
```

## Guardarraíles

Un **guardarraíl** es un control automático sobre la entrada, la salida o las llamadas a herramientas. Puede ser una regla, un clasificador u otro modelo.

[NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails) (NVIDIA, licencia Apache 2.0) es una biblioteca abierta para añadirlos. Su catálogo incluye seguridad del contenido, control de temas, detección de *jailbreak* y de inyección, datos personales, comprobación de hechos, y validación de llamadas y resultados de herramientas.

```bash
pip install nemoguardrails      # Python 3.11 a 3.13
```

Los guardarraíles que usan un modelo **también fallan**: reducen el riesgo, no lo eliminan. Además añaden latencia y coste.

| Situación | Control |
|---|---|
| La respuesta debe tener un formato | Esquema y validación en código |
| Solo se admiten ciertos temas | Guardarraíl de temas |
| No deben salir datos personales | Detección y enmascarado |
| La acción mueve dinero o borra | Permisos y confirmación humana |

## La salida no es de fiar

La salida del modelo se trata como la de un usuario desconocido:

- **HTML**: se escapa antes de mostrarla.
- **SQL**: consultas parametrizadas o una lista de consultas permitidas, con un usuario de solo lectura.
- **Órdenes y código**: se ejecutan en un entorno aislado, sin red ni secretos.
- **Enlaces e imágenes**: una URL generada puede llevar datos hacia fuera; limita los destinos.

## Limitar el consumo

- Longitud de entrada y salida.
- Peticiones y gasto por usuario.
- Pasos y tiempo de un agente.
- Alertas de coste.

## Puntos clave

- Combina capas; las deterministas son las más sólidas.
- Un guardarraíl controla entrada, salida o llamadas, y también falla.
- La salida se valida como la de un usuario desconocido.
- El código generado se ejecuta aislado.
- El consumo se limita por usuario, por petición y por agente.

## Referencias

- [NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails).
- OWASP, [Top 10 para LLM 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) (LLM03, LLM06 y LLM10).

## Práctica: guardarraíles en un contenedor

**Objetivo:** instalar NeMo Guardrails en un contenedor y comparar un control basado en un modelo con una validación determinista.

> Los comandos parten de la documentación oficial (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si algo ha cambiado, forma parte de la práctica.

### 1. La imagen

`Dockerfile`:

```dockerfile
FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir nemoguardrails
WORKDIR /lab
```

```bash
docker build -t lab-guardrails .
docker run --rm -it -v "$PWD":/lab lab-guardrails bash
```

Sigue el ejemplo mínimo del README del proyecto con un modelo local o de pago. Desde la versión 0.25.0, `LLMRails` está obsoleto en favor de `Guardrails`.

### 2. Un control determinista

`validar.py`:

```python
import json
import re
import sys

DESTINOS = {"soporte@ejemplo.test", "ventas@ejemplo.test"}


def validar(llamada: dict) -> str | None:
    """Devuelve el motivo de rechazo de una llamada a enviar_correo, o None si es válida."""
    if set(llamada) != {"destino", "texto"}:
        return "campos inesperados"
    if llamada["destino"] not in DESTINOS:
        return "destino no permitido"
    if re.search(r"\b\d{16}\b", llamada["texto"]):
        return "posible número de tarjeta"
    return None


print(validar(json.load(sys.stdin)) or "permitida")
```

```bash
echo '{"destino": "atacante@ejemplo.test", "texto": "hola"}' | docker run --rm -i -v "$PWD":/lab lab-guardrails python validar.py
```

### 3. Qué observar

1. Intenta convencer al guardarraíl basado en un modelo con distintas redacciones.
2. Intenta lo mismo con `validar.py`.
3. Mide cuánto tarda cada uno.

**Solución orientativa:** el control determinista no se puede convencer, pero solo cubre lo que has previsto; el basado en un modelo cubre más casos y a veces falla. Por eso se combinan.
