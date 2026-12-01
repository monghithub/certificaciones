# Trabajo en equipo

## Objetivos de aprendizaje

- **4.1** Comparar los flujos de ramas más usados: desarrollo basado en el tronco, GitHub flow y Git Flow.
- **4.2** Preparar una buena solicitud de cambios: commits pequeños y con sentido.
- **4.3** Escribir mensajes de commit útiles, con Conventional Commits.
- **4.4** Proteger la rama principal con las reglas de la forja.

Esta lección no tiene laboratorio propio: recoge lo que dicen las fuentes de cada flujo y cómo trabaja este mismo repositorio.

## Tres flujos

| Flujo | Ramas | Cuándo encaja |
|---|---|---|
| **Desarrollo basado en el tronco** | Una rama principal; ramas de pocos días o ninguna | Entrega continua, equipos con buena integración continua |
| **GitHub flow** | `main` siempre desplegable; una rama por cambio, que entra con una solicitud de cambios | La mayoría de aplicaciones web y servicios |
| **Git Flow** | `main`, `develop`, ramas de funcionalidad, de versión y de corrección urgente | Software con varias versiones publicadas que mantener a la vez |

**Desarrollo basado en el tronco.** Su web lo define como un modelo en el que se colabora en una sola rama, el tronco, resistiendo la presión de crear otras ramas de larga duración. Si se usan ramas de funcionalidad, su regla clave es la duración: **un par de días como mucho**. Más tiempo, y la rama se convierte en lo que el modelo quiere evitar.

**GitHub flow.** Los pasos de la documentación de GitHub son crear una rama, hacer cambios, abrir una solicitud de cambios, atender los comentarios de la revisión, fusionarla y borrar la rama.

**Git Flow.** Su autor, Vincent Driessen, añadió en 2020 una nota a su artículo de 2010: el modelo se había tratado como un estándar o una panacea, y para las aplicaciones web, que se entregan de forma continua, recomienda un flujo más sencillo como GitHub flow. Git Flow sigue teniendo sentido si mantienes varias versiones publicadas a la vez.

```mermaid
flowchart LR
    MAIN["<b>main</b><br/>siempre desplegable"]
    RAMA["<b>Rama corta</b><br/>uno o dos días"]
    PR["<b>Solicitud de cambios</b><br/>revisión y CI"]
    DESP["<b>Despliegue</b>"]
    MAIN -->|"git switch -c"| RAMA
    RAMA -->|"push"| PR
    PR -->|"fusión"| MAIN
    MAIN --> DESP
    class MAIN componente
    class RAMA proceso
    class PR decision
    class DESP accion
    class PR foco
```

```nodos
MAIN:
  concepto: trunk-based-git
RAMA:
  titulo: Rama de vida corta
  texto: Cuanto más dura una rama, más diverge de main y más conflictos acumula. La web de desarrollo basado en el tronco habla de un par de días como mucho.
PR:
  titulo: Solicitud de cambios
  texto: Revisión de otra persona y comprobaciones automáticas antes de entrar en main.
DESP:
  titulo: Despliegue
  texto: Si main está siempre desplegable, cada fusión se puede publicar.
```

## Una buena solicitud de cambios

Quien revisa tiene que poder entenderla:

- **Pequeña:** un cambio con un propósito. Varios cambios sin relación van en solicitudes separadas.
- **Commits con sentido:** cada uno compila y deja las pruebas en verde, y se puede leer por separado. Los «arreglo», «otro intento» o «ahora sí» se funden antes de pedir revisión (lección 3).
- **Al día con `main`:** con rebase o con una fusión, según la regla del equipo.
- **Descripción:** qué cambia, por qué y cómo se ha probado.

## Mensajes de commit

Un buen mensaje explica **qué** y **por qué**; el cómo ya está en el diff. **Conventional Commits** (versión 1.0.0) añade una estructura que pueden leer las herramientas:

```text
<tipo>[ámbito opcional]: <descripción>

[cuerpo opcional]

[notas al pie opcionales]
```

| Tipo | Uso |
|---|---|
| `feat` | Funcionalidad nueva (en versionado semántico, sube la versión menor) |
| `fix` | Corrección de un error (sube el parche) |
| `docs`, `test`, `ci`, `refactor`… | Otros cambios, que la especificación permite |
| `!` o la nota `BREAKING CHANGE:` | Cambio incompatible (sube la versión mayor) |

Este repositorio los usa con el tema o el componente como ámbito: `feat(consola): diagramas con estilo editorial y tipos nuevos` o `fix(seguridad-web): distractores sin términos absolutos`.

## Proteger la rama principal

Las forjas permiten reglas sobre `main`. En GitHub, las **ramas protegidas** pueden exigir, entre otras cosas:

| Regla | Para qué |
|---|---|
| Revisiones de la solicitud de cambios antes de fusionar | Que otra persona lo vea |
| Comprobaciones de estado antes de fusionar | Que la CI pase |
| Historia lineal | Sin commits de fusión, si el equipo usa rebase o fusiones aplastadas |
| Commits firmados | Verificar la autoría |
| No permitir pushes forzados | Que nadie reescriba la historia compartida |

Así, la regla de oro de la lección 3 deja de depender de la memoria de cada uno.

## Puntos clave

- Desarrollo basado en el tronco: una rama principal y ramas de un par de días como mucho.
- GitHub flow: `main` desplegable y una rama con su solicitud de cambios para cada cambio.
- Git Flow encaja con varias versiones publicadas; su autor recomienda algo más sencillo para entrega continua.
- Solicitudes pequeñas, con commits que se entienden solos y una descripción del porqué.
- Conventional Commits: `tipo(ámbito): descripción`, con `feat`, `fix` y `!` para lo incompatible.
- Protege `main`: revisiones, CI obligatoria y sin pushes forzados.

## Referencias

- [Trunk Based Development](https://trunkbaseddevelopment.com/).
- GitHub Docs, [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow) y [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- Vincent Driessen, [A successful Git branching model](https://nvie.com/posts/a-successful-git-branching-model/), con la nota de 2020.
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).
