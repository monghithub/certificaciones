# Scripts robustos

## Objetivos de aprendizaje

- **4.1** Poner comillas a las variables y entender por qué `"$@"` no es lo mismo que `$*`.
- **4.2** Usar `set -euo pipefail` sabiendo dónde no protege.
- **4.3** Limpiar los recursos con `trap … EXIT` y crear temporales con `mktemp`.
- **4.4** Revisar los scripts con ShellCheck.

Todo se ha comprobado con bash 5.3 y ShellCheck 0.11.

## Comillas

Una variable sin comillas se **parte por los espacios** y sus trozos se interpretan como patrones. En un directorio con los ficheros `mi`, `informe.txt` y `mi informe.txt`:

```text
$ f="mi informe.txt"
$ ls -1 $f
informe.txt
mi
$ ls -1 "$f"
mi informe.txt
```

Sin comillas, `ls` recibió dos argumentos y mostró **otros dos ficheros**. Con `rm` en lugar de `ls`, habría borrado lo que no debía. La regla: **comillas dobles siempre** alrededor de las variables y las sustituciones (`"$f"`, `"$(date)"`), salvo que quieras partir a propósito.

Lo mismo con los argumentos del script. Con dos argumentos, `"mi informe.txt"` y `otro`:

```text
con "$@": 2 argumentos
con $*:   3 argumentos
```

`"$@"` reenvía los argumentos tal cual llegaron; `$*` sin comillas los vuelve a partir.

## set -euo pipefail

| Opción | Efecto |
|---|---|
| `-e` (*errexit*) | Termina el script si un comando falla |
| `-u` (*nounset*) | Error al usar una variable no definida: `NO_DEFINIDA: variable sin asignar` |
| `-o pipefail` | Una tubería falla si falla cualquiera de sus comandos |

Son una buena primera línea, pero `set -e` **tiene excepciones**: no actúa en un comando dentro de un `if`, de un `while`, ni a la izquierda de `&&` o `||`. Y la excepción **se extiende a todo lo que se ejecuta dentro**, incluidas las funciones:

```bash
#!/usr/bin/env bash
set -euo pipefail
falla() { false; echo "sigue tras false dentro de la función"; }
if falla; then echo "el if dio verdadero"; fi
falla && echo "...y tras &&"
echo "llegó al final"
```

```text
sigue tras false dentro de la función
el if dio verdadero
sigue tras false dentro de la función
...y tras &&
llegó al final
exit=0
```

El `false` de la función no detuvo nada, porque la función se llamó dentro de un `if` y antes de `&&`. Para comprobar errores dentro de una función que se usa así, hay que hacerlo de forma explícita (`false || return 1`).

## Limpiar con trap y mktemp

`mktemp` crea un fichero o directorio temporal con un nombre único e impredecible, y `trap … EXIT` ejecuta código al salir, también si el script falla:

```bash
#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"; echo "limpieza hecha"' EXIT
echo "trabajando en $tmp"
false
```

```text
trabajando en /tmp/tmp.XXXX
limpieza hecha
exit=1
```

El script falló en `false`, pero la limpieza se ejecutó. Nunca uses nombres fijos en `/tmp` (`/tmp/datos.txt`): otro proceso u otro usuario pueden crearlos o leerlos.

## ShellCheck

**ShellCheck** analiza un script y señala los errores típicos. Sobre este script:

```bash
#!/usr/bin/env bash
destino=$1
rm -rf $destino/*
for f in $(ls *.log); do
  cat $f | grep ERROR
done
cd /var/app
```

```text
3:8: warning: Use "${var:?}" to ensure this never expands to /* . [SC2115]
3:8: note: Double quote to prevent globbing and word splitting. [SC2086]
4:10: error: Iterating over ls output is fragile. Use globs. [SC2045]
4:15: note: Use ./*glob* or -- *glob* so names with dashes won't become options. [SC2035]
5:7: note: Double quote to prevent globbing and word splitting. [SC2086]
7:1: warning: Use 'cd ... || exit' or 'cd ... || return' in case cd fails. [SC2164]
```

El primer aviso es el grave: si `$1` llega vacío, `rm -rf $destino/*` se convierte en `rm -rf /*`. Con `"${destino:?}"`, bash aborta si la variable está vacía o no definida. Una versión corregida:

```bash
#!/usr/bin/env bash
set -euo pipefail
destino=${1:?uso: limpiar.sh DIRECTORIO}
rm -rf "${destino:?}"/*
for f in ./*.log; do
  grep ERROR "$f" || true
done
cd /var/app || exit 1
```

```mermaid
flowchart LR
    E["<b>Escribir el script</b>"]
    S["<b>Cabecera</b><br/>set -euo pipefail"]
    C["<b>Comillas</b><br/>&quot;$var&quot;, &quot;$@&quot;"]
    T["<b>trap EXIT</b><br/>y mktemp"]
    SC["<b>ShellCheck</b><br/>en la CI"]
    E --> S --> C --> T --> SC
    class E actor
    class S,C,T proceso
    class SC accion
    class SC foco
```

```nodos
E:
  titulo: Escribir
  texto: Un script que crece más allá de unas decenas de líneas, o que maneja datos complejos, suele estar mejor en Python.
S:
  concepto: set-e
C:
  titulo: Comillas
  texto: Evitan que las variables se partan por los espacios o se expandan como patrones.
T:
  concepto: trap
SC:
  concepto: shellcheck
```

## Puntos clave

- Pon comillas dobles a las variables y sustituciones; sin ellas, se parten y se expanden.
- Usa `"$@"` para reenviar los argumentos tal cual.
- `set -euo pipefail` ayuda, pero `-e` no actúa dentro de un `if` ni antes de `&&` o `||`, ni en las funciones llamadas ahí.
- `mktemp` para temporales y `trap '…' EXIT` para limpiar aunque el script falle.
- `"${var:?}"` aborta si la variable está vacía: imprescindible antes de un `rm -rf`.
- Pasa ShellCheck a todos los scripts, mejor en la CI.

## Referencias

- Bash, [Bash Reference Manual: The Set Builtin](https://tiswww.case.edu/php/chet/bash/bashref.html#The-Set-Builtin) y [Shell Parameter Expansion](https://tiswww.case.edu/php/chet/bash/bashref.html#Shell-Parameter-Expansion).
- ShellCheck, [SC2086](https://www.shellcheck.net/wiki/SC2086) y [SC2115](https://www.shellcheck.net/wiki/SC2115).
