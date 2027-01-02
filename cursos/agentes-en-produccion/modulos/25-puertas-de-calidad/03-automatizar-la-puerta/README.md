# Automatizar la puerta

## Objetivos de aprendizaje

- **2.5.3** Automatizar la puerta en un flujo de integración continua y conservar los resultados.

## El contrato: un código de salida

La puerta y el servidor de integración continua se entienden con un número. Todo programa termina con un **código de salida**: 0 significa que ha ido bien y cualquier otro, que ha fallado. GitHub Actions marca el paso como fallido si el código no es 0. En Python basta `sys.exit(1)`.

Esa sencillez tiene una ventaja: la puerta es un programa normal. Se ejecuta igual en tu ordenador que en el servidor, y puedes cambiar de servidor sin tocarla.

Conviene separar dos fallos que no significan lo mismo:

| Código | Significado | Qué hace el equipo |
|---|---|---|
| 0 | La candidata cumple las reglas | Sigue |
| 1 | La candidata las incumple | Lee los motivos y corrige |
| 2 u otro | No se ha podido evaluar: servicio caído, argumentos incorrectos | Arregla la evaluación y la repite |

Los dos últimos bloquean. Un error de la evaluación **no debe** acabar en 0: una puerta que se abre cuando se estropea no es una puerta. Ten en cuenta que una excepción no capturada en Python también termina en 1, así que el mensaje debe dejar claro cuál de los dos casos es.

```mermaid
flowchart LR
    PR["🔀 <b>Pull request</b><br/>cambia las instrucciones"] --> U["🧪 <b>Pruebas</b><br/>unitarias"]
    U --> G["🚦 <b>Puerta rápida</b><br/>evaluar.py"]
    G --> A["🗄️ <b>Artefacto</b><br/>resultados.json"]
    G -->|código 0| M["✅ <b>Se puede integrar</b>"]
    G -->|código 1| X["⛔ <b>Integración bloqueada</b>"]
    H["🌙 <b>Cada noche</b><br/>o a mano"] --> C["🔎 <b>Evaluación completa</b>"]
    C --> A
    class PR,A dato
    class U,G,C proceso
    class M accion
    class X aviso
    class H decision
```

```nodos
PR:
  titulo: Pull request
  texto: Un cambio de instrucciones, de modelo o de herramientas pasa por el mismo camino que el código.
U:
  titulo: Pruebas unitarias
  texto: Van primero porque son las más baratas. Si fallan, no se gasta en el modelo.
G:
  concepto: puerta-de-calidad
A:
  titulo: Artefacto
  texto: Fichero que el servidor guarda tras la ejecución. Se sube también cuando la puerta bloquea.
  seccion: 25-puertas-de-calidad/03-automatizar-la-puerta#conservar-los-resultados
M:
  titulo: Integrar
  texto: La comprobación es obligatoria en la rama principal, así que sin ella no se puede integrar.
X:
  titulo: Bloqueo
  texto: Los motivos salen en el registro y en el artefacto.
H:
  titulo: Ejecución programada
  texto: Detecta cambios que no vienen de un pull request, como una versión nueva del modelo del proveedor.
C:
  titulo: Evaluación completa
  texto: Todos los casos, con repeticiones. Tarda demasiado para cada cambio.
  seccion: 25-puertas-de-calidad/01-niveles-de-evaluacion
```

## Un flujo de ejemplo

Este flujo es **didáctico**: muestra cómo sería en el repositorio de Nara. El repositorio de este curso no lo usa, y su integración continua no llama a ningún modelo ni juez real. Si no conoces GitHub Actions, empieza por [su lección de Informática Básica](/c/informatica-basica/modulo/30-ci-cd-y-gitops/02-github-actions).

```yaml
name: Evaluación de Nara
on:
  pull_request:
  schedule:
    - cron: "17 3 * * *"    # cada noche a las 3:17 UTC
  workflow_dispatch:
permissions:
  contents: read            # lo único que necesita: leer el código
concurrency:
  group: evaluacion-${{ github.event_name }}-${{ github.ref }}
  cancel-in-progress: true  # un push nuevo cancela la evaluación del anterior
jobs:
  puerta-rapida:
    runs-on: ubuntu-24.04
    timeout-minutes: 10     # un agente en bucle no puede gastar sin fin
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.15"
      - name: Pruebas unitarias
        run: python -m unittest discover -s pruebas
      - name: Puerta de calidad
        timeout-minutes: 8    # vence antes que el trabajo, y así se guardan los resultados
        env:
          CLAVE_DEL_MODELO: ${{ secrets.CLAVE_DEL_MODELO }}   # solo en este paso
        run: python evaluar.py --nivel rapido --resultados resultados.json
      - name: Guardar los resultados
        if: ${{ !cancelled() }}   # también si la puerta ha bloqueado
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: evaluacion-rapida
          path: resultados.json
          if-no-files-found: error
          retention-days: 30
  evaluacion-completa:
    if: ${{ github.event_name != 'pull_request' }}
    runs-on: ubuntu-24.04
    timeout-minutes: 90
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.15"
      - name: Evaluación completa
        timeout-minutes: 80
        env:
          CLAVE_DEL_MODELO: ${{ secrets.CLAVE_DEL_MODELO }}
        run: python evaluar.py --nivel completo --intentos 5 --resultados resultados.json
      - name: Guardar los resultados
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: evaluacion-completa
          path: resultados.json
          if-no-files-found: error
          retention-days: 90
```

### Las decisiones de seguridad

- **Permisos mínimos.** `contents: read` para todo el flujo. Evaluar no requiere escribir en el repositorio.
- **Acciones fijadas** por el SHA completo del commit, con la versión en un comentario. Una etiqueta como `v7` la puede mover quien controle la acción. GitHub ofrece además ficheros de bloqueo (*workflow dependency lockfiles*), que su documentación considera la protección más completa.
- **Secretos, los justos.** La clave del modelo llega solo al paso que la usa, con un límite de gasto en el proveedor. GitHub no entrega los secretos a los flujos lanzados desde un fork, ni los de Actions a los que lanza Dependabot: ahí la evaluación debe terminar en 2, y alguien del equipo revisa el cambio y la lanza desde una rama propia.
- **`pull_request`, no `pull_request_target`.** El segundo se ejecuta con los permisos del repositorio de destino. Ejecutar ahí el código de un desconocido le daría acceso a lo que protege.
- **Datos.** El artefacto contiene conversaciones. Los casos no deben llevar datos personales. Trátalo como un fichero que puede leer cualquiera con acceso al repositorio.

## Que la puerta sea obligatoria

Un flujo que falla no impide nada por sí solo. Hay que marcar la comprobación como **obligatoria** en la protección de la rama principal.

Tampoco basta si quien propone el cambio puede aflojar la puerta. Con `pull_request` se ejecuta la versión del propio cambio, incluidos `evaluar.py`, los umbrales, los casos y el flujo. Exige la aprobación de un responsable para esos ficheros: en GitHub se declaran en `CODEOWNERS`, y la protección de la rama debe requerir su revisión.

Dos detalles de GitHub cambian el resultado:

- **Un trabajo omitido por un `if` cuenta como superado.** `evaluacion-completa` se omite en los *pull requests* y aparecerá como correcta. Marca como obligatoria `puerta-rapida`, no la otra.
- **Un flujo omitido por un filtro de rutas se queda pendiente** y bloquea la integración. Si filtras con `paths`, un cambio en la documentación no podrá integrarse nunca. Como alternativa, lanza siempre el flujo y decide dentro si hay algo que evaluar.

## Conservar los resultados

El registro dice «bloqueado». Para saber por qué, y para comparar dentro de tres meses, hace falta el detalle. Guarda en el fichero de resultados:

- La versión del agente, la huella de los casos y la versión de los evaluadores.
- El resultado de **cada caso e intento**, no solo la tasa. Sin eso no se puede hacer una comparación pareada.
- Los motivos del bloqueo, el coste y la duración.
- Las trayectorias de los intentos fallidos.

La subida se ejecuta con `!cancelled()`. Sin esa condición, GitHub se salta los pasos posteriores a un fallo y **perderías los resultados justo cuando la puerta bloquea**. `if-no-files-found: error` evita el caso contrario: que la evaluación no haya escrito nada y nadie se entere.

Un detalle más: cuando vence el `timeout-minutes` del **trabajo**, GitHub lo cancela, y `!cancelled()` ya no se cumple. Por eso el paso de la evaluación tiene su propio límite, más corto: al vencer falla el paso, no se cancela el trabajo. Para que haya algo que guardar, el programa debe escribir los resultados a medida que los obtiene.

## Dónde guardar cada cosa

| Necesidad | Dónde |
|---|---|
| Investigar el fallo de hoy | Artefacto del flujo, con días de retención |
| Comparar versiones a lo largo de meses | Almacén propio o base de datos; los artefactos caducan |
| Saber con qué evaluación se desplegó una versión | Junto a la versión desplegada, sin caducidad |
| Que quien revisa lo vea sin descargar nada | Resumen del trabajo (`GITHUB_STEP_SUMMARY`) |

**Cuándo no usar este flujo tal cual:** si la evaluación dura horas o necesita datos reales de clientes. En su lugar, ejecútala en una infraestructura propia y deja en el servidor de integración solo la comprobación del resultado.

## El error típico

**`continue-on-error: true` o `|| true` «de forma temporal».** El paso falla, el flujo sale verde y la puerta deja de existir sin que nadie lo decida. Lo mismo ocurre al relanzar hasta que salga bien. Si la puerta falla a menudo sin motivo, el problema está en sus umbrales o en sus casos; arréglalo ahí.

## Puntos clave

- La puerta es un programa que termina en 0 si el cambio puede avanzar.
- Un error de la evaluación también bloquea.
- Permisos de solo lectura, acciones fijadas por SHA y secretos solo en el paso que los usa.
- Marca la comprobación como obligatoria y recuerda que un trabajo omitido cuenta como superado.
- Guarda los resultados aunque la puerta bloquee, con el detalle por caso e intento.
- Este ejemplo es didáctico: los jueces reales no entran en la integración continua de este curso.

## Referencias

GitHub Docs, consultado el 2027-01-02:

- [Códigos de salida](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/set-exit-codes) y [sintaxis de los flujos](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax).
- [Uso seguro](https://docs.github.com/en/actions/reference/security/secure-use), [ficheros de bloqueo](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles) y [secretos](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).
- [Artefactos](https://docs.github.com/en/actions/tutorials/store-and-share-data) y [comprobaciones de estado](https://docs.github.com/en/pull-requests/reference/status-checks).
