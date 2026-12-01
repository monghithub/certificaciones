# Redirecciones y tuberías

## Objetivos de aprendizaje

- **3.1** Redirigir la entrada, la salida y los errores, y entender por qué importa el orden.
- **3.2** Combinar comandos con tuberías para analizar datos.
- **3.3** Saber qué código devuelve una tubería y usar `pipefail` y `PIPESTATUS`.
- **3.4** Usar `xargs` y la sustitución de comandos con cuidado.

Todo se ha comprobado con bash 5.3.

## Tres flujos

Todo proceso empieza con tres **descriptores de fichero**:

| Número | Nombre | Por defecto |
|---|---|---|
| 0 | Entrada estándar (*stdin*) | El teclado |
| 1 | Salida estándar (*stdout*) | La terminal |
| 2 | Salida de errores (*stderr*) | La terminal |

Separar los datos (1) de los errores (2) permite procesar la salida sin que los mensajes de error se cuelen.

| Redirección | Efecto |
|---|---|
| `cmd > f` | stdout a `f`, sobrescribiendo |
| `cmd >> f` | stdout a `f`, añadiendo al final |
| `cmd 2> errores.log` | stderr a un fichero |
| `cmd > f 2>&1` | stdout y stderr al mismo fichero |
| `cmd &> f` | Lo mismo, abreviado en bash |
| `cmd < datos.txt` | stdin desde un fichero |
| `cmd 2>/dev/null` | Descartar los errores |

## El orden importa

Las redirecciones se aplican **de izquierda a derecha**, y `2>&1` significa «2 apunta a donde apunta 1 **ahora**». Con `ls` sobre un directorio que no existe y otro que sí:

```text
$ ls /noexiste . > o1.txt 2>&1
→ en o1.txt: el error y el listado

$ ls /noexiste . 2>&1 > o2.txt
→ el error sale por la terminal (o por la tubería), y en o2.txt solo está el listado
```

En el segundo caso, cuando se procesa `2>&1`, la salida estándar aún es la terminal, así que stderr se queda ahí; después stdout se redirige al fichero.

```mermaid
flowchart LR
    subgraph BIEN["<b>Primero el fichero</b>"]
        B1["<b>stdout</b>"] --> BF[("<b>o1.txt</b>")]
        B2["<b>stderr</b>"] --> BF
    end
    subgraph MAL["<b>Primero 2&gt;&amp;1</b>"]
        M1["<b>stdout</b>"] --> MF[("<b>o2.txt</b>")]
        M2["<b>stderr</b>"] --> MT["<b>terminal</b>"]
    end
    BIEN ~~~ MAL
    class B1,M1,B2,M2 componente
    class BF,MF dato
    class MT aviso
    class M2 foco
```

```nodos
BIEN:
  titulo: Primero el fichero
  texto: stdout ya apunta a o1.txt cuando se procesa 2>&1, así que los errores van al mismo sitio.
B1:
  concepto: descriptor
B2:
  titulo: stderr
  texto: Sigue a stdout al fichero.
BF:
  titulo: o1.txt
  texto: Contiene el error y el listado.
MAL:
  titulo: Primero 2>&1
  texto: Cuando se procesa 2>&1, stdout aún es la terminal; después se redirige solo stdout.
M1:
  titulo: stdout
  texto: Va al fichero.
M2:
  titulo: stderr
  texto: Se queda en la terminal, porque copió el destino de stdout antes de que cambiara.
MF:
  titulo: o2.txt
  texto: Solo contiene el listado.
MT:
  titulo: Terminal
  texto: Aquí acaban los errores, que se pierden si se esperaba encontrarlos en el fichero.
```

## Tuberías

Una **tubería** (`|`) conecta la salida estándar de un comando con la entrada del siguiente. Cada comando hace una cosa y se combinan. Para contar los códigos de estado de un registro de acceso:

```text
$ cat acceso.log
GET /a 200
GET /b 404
POST /a 200
GET /a 500
GET /c 404

$ awk '{print $3}' acceso.log | sort | uniq -c | sort -rn
      2 404
      2 200
      1 500
```

| Herramienta | Para qué |
|---|---|
| `grep patrón` | Filtrar líneas |
| `awk '{print $3}'` | Extraer columnas, calcular |
| `sed 's/a/b/'` | Sustituir texto |
| `sort`, `uniq -c` | Ordenar y contar repeticiones (`uniq` solo junta líneas consecutivas, por eso va tras `sort`) |
| `head`, `tail -f` | Las primeras o las últimas líneas; seguir un fichero que crece |
| `cut`, `tr`, `wc -l` | Cortar campos, cambiar caracteres, contar líneas |

## El código de una tubería

El código de salida de una tubería es el del **último comando**. Un fallo en medio pasa inadvertido:

```text
$ false | true;  echo $?
0
$ set -o pipefail
$ false | true;  echo $?
1
$ false | true | (exit 3);  echo "${PIPESTATUS[@]}"
1 0 3
```

Con **`set -o pipefail`**, la tubería falla si falla cualquier comando. `PIPESTATUS` guarda el código de cada uno. Ojo con `grep` al final de una tubería: devuelve 1 si no encuentra nada, que con `pipefail` cuenta como fallo.

## xargs y sustitución de comandos

- `$(comando)` sustituye la salida del comando en la línea: `fecha=$(date +%F)`.
- `xargs` convierte líneas de su entrada en argumentos de otro comando: `find . -name '*.tmp' -print0 | xargs -0 rm`.

Los nombres de fichero pueden tener espacios e incluso saltos de línea. Por eso, con `find` se usa `-print0` y con `xargs`, `-0`: separan con el carácter nulo, que no puede aparecer en un nombre. Las comillas se tratan en la lección siguiente.

## Puntos clave

- 0 es stdin, 1 stdout y 2 stderr; separar datos y errores permite procesar la salida.
- Las redirecciones se aplican de izquierda a derecha: `> f 2>&1` junta los dos en el fichero; `2>&1 > f`, no.
- Las tuberías conectan stdout con stdin; `sort | uniq -c` cuenta repeticiones.
- El código de una tubería es el del último comando; usa `set -o pipefail` y, si hace falta, `PIPESTATUS`.
- Con nombres de fichero, `find -print0 | xargs -0` evita los problemas con espacios.

## Referencias

- Bash, [Bash Reference Manual: Redirections](https://tiswww.case.edu/php/chet/bash/bashref.html#Redirections) y [Pipelines](https://tiswww.case.edu/php/chet/bash/bashref.html#Pipelines).
- Linux, [bash(1)](https://man7.org/linux/man-pages/man1/bash.1.html).
