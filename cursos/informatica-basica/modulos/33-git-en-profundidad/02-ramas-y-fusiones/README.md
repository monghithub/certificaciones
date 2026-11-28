# Ramas y fusiones

## Objetivos de aprendizaje

- **2.1** Crear y cambiar de rama, y explicar qué ocurre en cada caso.
- **2.2** Distinguir una fusión por avance rápido de una fusión de tres vías.
- **2.3** Resolver un conflicto de fusión.
- **2.4** Elegir entre fusionar con `--no-ff`, con avance rápido o aplastando los commits.

Todo se ha comprobado con Git 2.53 en repositorios de prueba. Los mensajes de Git aparecen en español porque es el idioma del sistema.

## Crear y cambiar de rama

| Comando | Qué hace |
|---|---|
| `git switch -c tema` | Crea la rama `tema` en el commit actual y cambia a ella |
| `git switch main` | Cambia a `main`: mueve HEAD y actualiza el directorio de trabajo |
| `git switch -c tema origin/tema` | Crea una rama local que sigue a una remota |
| `git branch -d tema` | Borra la rama si ya está fusionada; `-D` la borra aunque no lo esté |

`git switch` (desde Git 2.23) separa lo que antes hacía `git checkout`, que también restauraba ficheros. Si tienes cambios sin guardar que chocan con la otra rama, Git no cambia; los guardas con un commit o con `git stash` (lección 5).

## Avance rápido o tres vías

```mermaid
flowchart LR
    subgraph FF["<b>Avance rápido</b>"]
        F0["<b>base</b>"] --> F1["<b>A1</b>"] --> F2["<b>A2</b><br/>main y funcionalidad"]
    end
    subgraph TV["<b>Tres vías</b>"]
        T0["<b>A2</b><br/>base común"] --> T1["<b>C1</b><br/>en main"]
        T0 --> T2["<b>B1</b><br/>en otra"]
        T1 --> M["<b>Merge</b><br/>dos padres"]
        T2 --> M
    end
    FF ~~~ TV
    class F0,F1,F2,T0,T1,T2 componente
    class M proceso
    class M foco
```

```nodos
FF:
  concepto: fast-forward
F0:
  titulo: Base
  texto: El último commit de main antes de crear la rama.
F1:
  titulo: A1
  texto: Primer commit de la rama funcionalidad.
F2:
  titulo: Avance rápido
  texto: main no tenía commits propios, así que la fusión solo movió su referencia de a660cac a ee2d2e3.
TV:
  concepto: merge-commit
T0:
  titulo: Ancestro común
  texto: Git compara las dos puntas con este commit para saber qué cambió cada lado. Lo da git merge-base.
T1:
  titulo: Cambio en main
  texto: main avanzó por su cuenta mientras se trabajaba en la otra rama.
T2:
  titulo: Cambio en la rama
  texto: El trabajo de la rama otra.
M:
  titulo: Commit de fusión
  texto: Tiene dos padres. En la prueba, git cat-file -p HEAD mostró dos líneas parent.
```

Las dos situaciones, tal como las mostró Git:

```text
$ git merge funcionalidad
Actualizando a660cac..ee2d2e3
Fast-forward

$ git merge --no-edit otra
*   37b7b62 Merge branch 'otra'
|\
| * 50b725a B1
* | 18659dc C1
|/
* ee2d2e3 A2
```

- **Avance rápido:** la rama destino no tiene commits propios desde que se separaron. Git solo mueve la referencia; no hay commit nuevo.
- **Tres vías:** las dos ramas han avanzado. Git busca el **ancestro común**, calcula qué cambió cada lado y crea un **commit de fusión** con dos padres.

## Conflictos

Si las dos ramas cambian las mismas líneas, Git no puede decidir. En la prueba, `main` subió el precio a 11 y la rama `subida`, a 12:

```text
$ git merge subida
CONFLICTO (contenido): Conflicto de fusión en tarifa.txt

$ cat tarifa.txt
<<<<<<< HEAD
precio = 11
=======
precio = 12
>>>>>>> subida
```

Para resolverlo:

1. Edita el fichero y deja el contenido correcto, sin las marcas.
2. `git add tarifa.txt` para marcarlo como resuelto (`git status` lo mostraba como `UU`).
3. `git commit` para completar la fusión.

Si prefieres empezar de nuevo, `git merge --abort` deja todo como estaba antes; en la prueba, `git status` quedó vacío. Un conflicto no es un error: es Git pidiéndote una decisión que no puede tomar. Las ramas cortas y los commits pequeños hacen que haya menos y que sean más fáciles.

## Cómo integrar

| Opción | Resultado | Cuándo |
|---|---|---|
| Avance rápido | Historia lineal, sin rastro de la rama | Cambios pequeños que ya están al día |
| `git merge --no-ff` | Siempre un commit de fusión que agrupa la rama | Quieres ver en la historia qué commits fueron juntos |
| Fusión aplastada (`--squash`) | Un único commit con todos los cambios | La historia de la rama tiene commits de «arreglo» que no aportan |
| Rebase y avance rápido | Historia lineal con todos los commits | Equipos que prefieren una historia lineal (lección 3) |

Con `--no-ff`, Git creó un commit de fusión aunque se podía avanzar rápido:

```text
*   f1a016e Merge branch 'mini'
|\
| * 074b750 mini
|/
```

Ninguna es la correcta en general. Lo importante es que el equipo elija una y la aplique de forma coherente, por ejemplo con la configuración de las solicitudes de cambios de la forja.

## Puntos clave

- Una rama nueva es una referencia nueva; `git switch` mueve HEAD y actualiza los ficheros.
- Si la rama destino no ha avanzado, la fusión es un avance rápido y no crea commit.
- Si las dos han avanzado, Git fusiona a tres vías desde el ancestro común y crea un commit con dos padres.
- Un conflicto aparece cuando los dos lados cambian lo mismo: se edita, se hace `git add` y se confirma.
- `git merge --abort` deshace una fusión a medias.
- `--no-ff`, `--squash` y rebase dan historias distintas; el equipo elige una.

## Referencias

- Git, [git-merge](https://git-scm.com/docs/git-merge) y [git-switch](https://git-scm.com/docs/git-switch).
- Pro Git, [Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell).
