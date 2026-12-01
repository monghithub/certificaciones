# Recuperar errores

## Objetivos de aprendizaje

- **5.1** Deshacer cambios con `restore` y `reset`, sabiendo qué hace cada modo de `reset`.
- **5.2** Deshacer un commit ya compartido con `revert`.
- **5.3** Recuperar commits «perdidos» con el reflog.
- **5.4** Encontrar el commit que introdujo un fallo con `bisect`, y apartar trabajo con `stash`.

Todo se ha comprobado con Git 2.53 en repositorios de prueba.

## Qué herramienta para cada error

```mermaid
flowchart LR
    Q{"<b>¿El commit ya<br/>está compartido?</b>"}
    R["<b>git revert</b><br/>commit que deshace"]
    L{"<b>¿Qué quieres<br/>conservar?</b>"}
    S["<b>reset --soft</b><br/>cambios en el índice"]
    M["<b>reset --mixed</b><br/>cambios sin añadir"]
    H["<b>reset --hard</b><br/>nada"]
    RL["<b>git reflog</b><br/>para volver atrás"]
    Q -->|"sí"| R
    Q -->|"no"| L
    L -->|"todo, preparado"| S
    L -->|"todo, sin preparar"| M
    L -->|"nada"| H
    H -.->|"si te equivocas"| RL
    class Q,L decision
    class R idea
    class S,M,H proceso
    class RL accion
    class R,RL foco
```

```nodos
Q:
  titulo: ¿Compartido?
  texto: Si otros ya tienen el commit, reescribir la historia les crea problemas.
  seccion: 33-git-en-profundidad/03-reescribir-la-historia#la-regla-de-oro
R:
  concepto: revert
L:
  titulo: Solo en tu equipo
  texto: Puedes mover la rama con reset. El modo decide qué pasa con el índice y con los ficheros.
S:
  titulo: reset --soft
  texto: Mueve la rama; los cambios del commit deshecho quedan preparados en el índice, listos para otro commit.
M:
  titulo: reset --mixed
  texto: El modo por defecto. Mueve la rama y vacía el índice; los cambios quedan en los ficheros, sin añadir.
H:
  titulo: reset --hard
  texto: Mueve la rama y deja el índice y los ficheros igual que el commit. Lo que no estaba confirmado se pierde.
RL:
  concepto: reflog
```

## reset y restore

`git reset` **mueve la rama** a otro commit. Tras dos commits que escriben `1` y `2` en un fichero, `git reset HEAD~1` en sus tres modos dejó:

| Modo | HEAD | `git status` | Contenido del fichero |
|---|---|---|---|
| `--soft` | `uno` | `M` en la primera columna (preparado) | `1, 2` |
| `--mixed` | `uno` | `M` en la segunda columna (sin preparar) | `1, 2` |
| `--hard` | `uno` | limpio | `1` |

`git restore` trabaja con **ficheros**, no con commits:

| Comando | Qué hace |
|---|---|
| `git restore fichero` | Descarta los cambios del directorio de trabajo; vuelve a la versión del índice |
| `git restore --staged fichero` | Saca el fichero del índice sin tocar tus cambios |
| `git restore --source=HEAD~2 fichero` | Trae la versión de un commit concreto |

`reset --hard` y `restore fichero` borran cambios no confirmados que **Git no puede recuperar**, porque nunca llegaron al repositorio. Antes de usarlos, `git stash` o un commit temporal.

## revert: deshacer sin reescribir

En una rama compartida no se mueve la historia hacia atrás. `git revert` crea un **commit nuevo** con el cambio inverso:

```text
$ git revert --no-edit HEAD
33afa54 Revert "dos"
3e64517 dos
371ec8b uno
```

El fichero volvió a contener solo `1`, y nadie tiene que reescribir nada: el próximo `pull` trae el commit de reversión como cualquier otro.

## El reflog

El **reflog** registra cada movimiento de HEAD y de las ramas en tu repositorio. Tras un `reset --hard` de dos commits, ahí seguía el commit «perdido»:

```text
$ git reset --hard HEAD~2
$ git reflog -3
ee2d2e3 HEAD@{0}: reset: moving to HEAD~2
37b7b62 HEAD@{1}: checkout: moving from tema to main
190ae92 HEAD@{2}: rebase (finish): returning to refs/heads/tema
$ git reset --hard 37b7b62        # de vuelta donde estaba
```

Sirve tras un rebase que salió mal, una rama borrada o commits hechos con HEAD separado. Dos límites:

- Es **local**: no se sube con push y cada clon tiene el suyo.
- **Caduca**: por defecto, las entradas se borran a los 90 días, y a los 30 si su commit ya no es alcanzable desde la rama. Después, la recolección de basura elimina los objetos.

## bisect y stash

`git bisect` hace una **búsqueda binaria** en la historia. Le dices un commit bueno y uno malo, y va desplegando el del medio. Con `git bisect run`, un comando decide en cada paso: código 0 es bueno y de 1 a 127 (salvo 125, que significa «sáltalo») es malo.

En una rama de 8 commits en la que el sexto introducía un fichero `estado.txt` con un fallo:

```text
$ git bisect start HEAD <commit bueno>
$ git bisect run sh -c '! test -f estado.txt'
[34de21e] cambio 4
[af2e8e1] cambio 6
[adece84] cambio 5
af2e8e114558ca251668180a62b35c2e3d342395 is the first bad commit
$ git bisect reset
```

Tres pruebas para 8 commits. Con 1000 commits bastarían unas 10. Lo que hace falta es una prueba automática que diga si un commit está bien.

`git stash` **aparta** los cambios sin confirmar y deja el directorio limpio, por ejemplo para cambiar de rama un momento:

```text
$ git stash             # el directorio queda limpio
$ git stash list
stash@{0}: WIP on main: 33afa54 Revert "dos"
$ git stash pop         # los cambios vuelven
```

Úsalo para interrupciones cortas. Para algo que vas a retomar mañana, un commit en una rama es más fácil de encontrar.

## Puntos clave

- `reset` mueve la rama: `--soft` deja los cambios preparados, `--mixed` sin preparar y `--hard` los descarta.
- `restore` trabaja con ficheros: descarta cambios o los saca del índice.
- Lo que nunca se confirmó ni se añadió no se puede recuperar; guárdalo antes con `stash` o con un commit.
- En ramas compartidas se deshace con `revert`, que añade un commit inverso.
- El reflog guarda por dónde ha pasado HEAD; es local y caduca a los 90 días (30 para lo inalcanzable).
- `git bisect run` encuentra el commit culpable con unas pocas pruebas automáticas.

## Referencias

- Git, [git-reset](https://git-scm.com/docs/git-reset), [git-restore](https://git-scm.com/docs/git-restore) y [git-revert](https://git-scm.com/docs/git-revert).
- Git, [git-reflog](https://git-scm.com/docs/git-reflog) y [git-gc](https://git-scm.com/docs/git-gc).
- Git, [git-bisect](https://git-scm.com/docs/git-bisect) y [git-stash](https://git-scm.com/docs/git-stash).
