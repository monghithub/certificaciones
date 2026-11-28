# El modelo de objetos

## Objetivos de aprendizaje

- **1.1** Describir los objetos de Git (blob, árbol y commit) y cómo se identifican por su hash.
- **1.2** Explicar qué es una rama y qué es HEAD.
- **1.3** Seguir el recorrido de un cambio: directorio de trabajo, índice y repositorio.
- **1.4** Inspeccionar el repositorio con cat-file, rev-parse y log.

Todo se ha comprobado con Git 2.53 en un repositorio de prueba. Con `GIT_AUTHOR_DATE` y `GIT_COMMITTER_DATE` fijas, los hashes de los commits salen siempre iguales.

## Git guarda instantáneas, no diferencias

Git es, por dentro, un **almacén de objetos** direccionado por contenido: cada objeto se guarda con el hash de lo que contiene. Hay cuatro tipos; los tres que importan a diario son:

| Objeto | Qué contiene |
|---|---|
| **Blob** | El contenido de un fichero, sin su nombre |
| **Árbol** (*tree*) | Un directorio: nombres, permisos y el hash de cada blob o subárbol |
| **Commit** | Un árbol (la instantánea completa), sus padres, el autor, el confirmador y el mensaje |

El cuarto es la **etiqueta anotada**, que apunta a un commit con su propio mensaje y firma.

El hash depende solo del contenido. El texto `hola` seguido de un salto de línea da siempre el mismo identificador, en cualquier repositorio:

```text
$ echo "hola" | git hash-object --stdin
5c1b14949828006ed75a3e8858957f86a2f7e2eb
```

Tras el primer commit, `git cat-file` muestra la cadena completa:

```text
$ git cat-file -p HEAD
tree 801e45332eddf6a31000c9c885c163b5590a9110
author Ana <ana@example.com> 1795251600 +0100
committer Ana <ana@example.com> 1795251600 +0100

Primer commit

$ git cat-file -p HEAD^{tree}
100644 blob 5c1b14949828006ed75a3e8858957f86a2f7e2eb    saludo.txt
```

```mermaid
flowchart LR
    MAIN["<b>main</b><br/>refs/heads/main"]
    HEAD["<b>HEAD</b><br/>ref: refs/heads/main"]
    C["<b>commit a660cac</b><br/>Primer commit"]
    T["<b>árbol 801e453</b>"]
    B["<b>blob 5c1b149</b><br/>«hola»"]
    HEAD --> MAIN --> C --> T -->|"saludo.txt"| B
    class HEAD,MAIN accion
    class C componente
    class T capa
    class B dato
    class C foco
```

```nodos
HEAD:
  concepto: head
MAIN:
  concepto: referencia-git
C:
  concepto: commit-git
T:
  concepto: tree
B:
  concepto: blob
```

Consecuencias del diseño:

- **Un commit es una instantánea completa**, no una lista de cambios. El diff se calcula al vuelo comparando dos árboles.
- **Los ficheros iguales no ocupan dos veces**: comparten blob.
- **Cambiar cualquier cosa de un commit** (mensaje, fecha, padre) cambia su hash, y por tanto el de todos sus descendientes. Eso hace la historia verificable y explica por qué reescribirla crea commits nuevos (lección 3).

Git usa SHA-1 por defecto (`git rev-parse --show-object-format` lo dice). Existe un formato con SHA-256, pensado como sucesor: `git init --object-format=sha256` crea un repositorio cuyos identificadores tienen 64 caracteres. Cada repositorio usa uno de los dos, así que antes de adoptarlo comprueba que lo admiten tus herramientas y tu forja.

## Ramas y HEAD

Una **rama** es un fichero con el hash de un commit. Nada más:

```text
$ cat .git/refs/heads/main
a660cac1a4e9e92c510c459bcd610d830a1a49e9
$ cat .git/HEAD
ref: refs/heads/main
```

Por eso crear una rama es instantáneo y no copia nada. Al hacer un commit, Git crea el objeto y mueve la rama a la que apunta `HEAD`.

**HEAD** dice qué tienes desplegado. Si apunta a una rama, los commits nuevos la hacen avanzar. Si apunta directamente a un commit (por ejemplo, tras `git switch --detach a660cac`), HEAD queda **separado**: puedes hacer commits, pero ninguna rama los recoge, y al cambiar de rama solo te queda el reflog para encontrarlos (lección 5).

## Tres lugares

| Lugar | Qué es | Comando que mueve hacia él |
|---|---|---|
| **Directorio de trabajo** | Los ficheros que editas | `git restore` (desde el índice) |
| **Índice** | La instantánea que se prepara para el próximo commit | `git add` |
| **Repositorio** | Los objetos y referencias de `.git` | `git commit` |

`git add` no se limita a «marcar» un fichero. En la prueba, justo después de `git add saludo.txt` y antes de ningún commit, el blob ya estaba en `.git/objects/5c/1b1494…`. Por eso lo que añadiste al índice se puede recuperar aunque después pierdas el fichero.

## Inspeccionar

| Comando | Para qué |
|---|---|
| `git cat-file -t <hash>` / `-p <hash>` | Tipo y contenido de un objeto |
| `git rev-parse HEAD`, `git rev-parse main~2` | Convertir un nombre en hash |
| `git log --oneline --graph --all` | La historia como grafo |
| `git show <commit>` | El commit y su diff con el padre |
| `git count-objects -v` | Cuántos objetos sueltos hay |

`HEAD~2` es el abuelo siguiendo el primer padre, y `HEAD^2`, el segundo padre de un commit de fusión.

## Puntos clave

- Git es un almacén de objetos identificados por el hash de su contenido: blob, árbol, commit y etiqueta.
- Un commit es una instantánea completa con sus padres; el diff se calcula al comparar.
- Cambiar cualquier dato de un commit cambia su hash y el de toda su descendencia.
- Una rama es un fichero con un hash, y crearla no copia nada.
- HEAD apunta a la rama actual; si apunta a un commit, está separado.
- `git add` ya guarda el contenido como blob en el repositorio.
- `cat-file`, `rev-parse` y `log --graph` permiten ver todo esto.

## Referencias

- Pro Git, [Git Internals: Git Objects](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects).
- Pro Git, [Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell).
- Git, [gitglossary](https://git-scm.com/docs/gitglossary) y [git-cat-file](https://git-scm.com/docs/git-cat-file).
- Git, [hash-function-transition](https://git-scm.com/docs/hash-function-transition).
