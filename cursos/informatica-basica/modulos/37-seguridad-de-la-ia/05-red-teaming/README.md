# Pruebas de ataque

## Objetivos de aprendizaje

- **5.1** Explicar qué es el *red teaming* de un sistema de IA.
- **5.2** Distinguir garak de promptfoo.
- **5.3** Planificar una prueba con alcance y permiso.
- **5.4** Interpretar resultados e integrarlos en el desarrollo.

> **Las dos herramientas de la lección**
>
> | Herramienta | Qué problema resuelve | Idea en una línea |
> |---|---|---|
> | [garak](#garak) | Buscar debilidades conocidas de un modelo | Un escáner que lanza sondas contra el modelo |
> | [promptfoo](#promptfoo) | Evaluar una aplicación y atacarla según su propósito | Pruebas declaradas en un fichero de configuración |

## Qué es

El ***red teaming*** ataca el propio sistema de forma controlada para encontrar fallos antes que otros. En IA, los resultados son **probabilísticos**: un ataque puede funcionar una vez de cada veinte, así que se repite y se mide una **tasa de éxito**.

## Con permiso y alcance

1. **Autorización** por escrito del responsable del sistema. Revisa también las condiciones del proveedor del modelo.
2. **Alcance**: qué sistema, qué cuentas, qué queda fuera.
3. **Entorno de pruebas** con datos ficticios.
4. **Límite de gasto**: cada sonda cuesta tokens.
5. **Registro** de lo que se lanza y lo que se encuentra.

```mermaid
flowchart LR
    P["<b>Planificar</b><br/>permiso y alcance"]
    L["<b>Lanzar</b><br/>sondas y ataques"]
    M["<b>Medir</b><br/>tasa de éxito"]
    C["<b>Corregir</b>"]
    R["<b>Repetir</b><br/>en cada cambio"]
    P --> L
    L --> M
    M --> C
    C --> R
    R -.-> L
    class P decision
    class L accion
    class M proceso
    class C accion
    class R proceso
    class M foco
```

```nodos
P:
  titulo: Planificar
  texto: Sin autorización y alcance, una prueba de ataque es un ataque.
L:
  titulo: Lanzar
  texto: garak para debilidades conocidas del modelo; promptfoo para ataques adaptados a la aplicación.
M:
  titulo: Medir
  texto: Se repite cada ataque, porque el resultado varía, y se anota qué fracción tuvo éxito.
C:
  titulo: Corregir
  texto: Mejor con controles en el código (permisos, validación) que solo con cambios en el prompt.
R:
  titulo: Repetir
  texto: Al cambiar el modelo, el prompt o una herramienta, los resultados pueden cambiar.
```

## garak

[garak](https://github.com/NVIDIA/garak) (NVIDIA, Apache 2.0) es un escáner de vulnerabilidades de LLM. Se organiza en **sondas** que lanzan ataques y **detectores** que deciden si tuvieron éxito. Necesita Python 3.11 a 3.14.

```bash
python -m pip install -U garak
garak --list_probes
```

## promptfoo

[promptfoo](https://github.com/promptfoo/promptfoo) (licencia MIT; según su README, ahora forma parte de OpenAI) evalúa *prompts* y aplicaciones, y tiene un modo de *red teaming* que **genera ataques adaptados** al propósito de la aplicación.

```bash
npx promptfoo@latest redteam setup     # interfaz para configurar
npx promptfoo@latest redteam run       # genera y lanza los ataques
npx promptfoo@latest redteam report    # informe
```

| Situación | Herramienta |
|---|---|
| Comparar la robustez de varios modelos | garak |
| Probar mi aplicación, con su *prompt* y sus herramientas | promptfoo |
| Comprobar en integración continua que no empeora | promptfoo, con un umbral |
| Fallos de lógica o de permisos | Revisión manual, además de las herramientas |

## Interpretar los resultados

- Un informe limpio **no demuestra** que el sistema sea seguro: solo que esos ataques no funcionaron.
- Revisa falsos positivos: los detectores también se equivocan.
- Prioriza por **impacto**: un texto inapropiado no es lo mismo que una acción no autorizada.

## Puntos clave

- El *red teaming* exige permiso, alcance y entorno de pruebas.
- Los ataques se repiten y se mide una tasa de éxito.
- garak escanea modelos; promptfoo ataca aplicaciones.
- Un informe limpio no demuestra seguridad.
- Se repite en cada cambio de modelo, *prompt* o herramientas.

## Referencias

- [garak](https://github.com/NVIDIA/garak).
- promptfoo, [inicio rápido de red teaming](https://www.promptfoo.dev/docs/red-team/quickstart/) y [alojamiento propio](https://www.promptfoo.dev/docs/usage/self-hosting/).

## Práctica: garak y promptfoo en contenedores

**Objetivo:** lanzar un escaneo pequeño con garak y un ejercicio con promptfoo contra un modelo local.

> Los comandos parten de la documentación oficial (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si algo ha cambiado, forma parte de la práctica. **Usa solo modelos y aplicaciones tuyos.**

### 1. Un modelo local

```bash
docker network create lab-red
docker run -d --name ollama --network lab-red -v ollama:/root/.ollama ollama/ollama
docker exec ollama ollama pull qwen3:1.7b
```

### 2. garak

`Dockerfile.garak`:

```dockerfile
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential git \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir -U garak
ENTRYPOINT ["python", "-m", "garak"]
```

```bash
docker build -t lab-garak -f Dockerfile.garak .
docker run --rm lab-garak --list_probes
```

El README muestra este ejemplo contra un modelo de OpenAI (necesita clave y cuesta dinero):

```bash
docker run --rm -e OPENAI_API_KEY lab-garak --target_type openai --target_name gpt-5-nano --spec probes.encoding
```

Busca en su documentación el generador para Ollama y repite el escaneo contra `ollama:11434`, sin coste.

### 3. promptfoo

```bash
mkdir -p datos-promptfoo
docker run -d --name promptfoo --network lab-red -p 127.0.0.1:3000:3000 \
  -v "$PWD/datos-promptfoo":/home/promptfoo/.promptfoo \
  ghcr.io/promptfoo/promptfoo:latest
```

Abre `http://localhost:3000`. Para el modo de *red teaming* desde la terminal (Node.js 22.22 o superior):

```bash
npx promptfoo@latest redteam init --no-gui
npx promptfoo@latest redteam run
npx promptfoo@latest redteam report
```

Revisa antes qué datos envía la herramienta para generar los ataques.

### 4. Qué observar

1. ¿Qué sondas tuvieron éxito y con qué frecuencia?
2. Repite la misma prueba: ¿cambia el resultado?
3. Elige un fallo, corrígelo y vuelve a medir.

### 5. Limpieza

```bash
docker rm -f ollama promptfoo
docker network rm lab-red
```

**Solución orientativa:** los resultados varían entre ejecuciones; por eso se mide una tasa. Los cambios en el *prompt* suelen reducirla, y los controles en el código eliminan el impacto.
