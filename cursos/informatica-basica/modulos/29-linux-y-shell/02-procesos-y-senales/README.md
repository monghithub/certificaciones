# Procesos y señales

## Objetivos de aprendizaje

- **2.1** Describir un proceso: PID, padre, estado y descriptores.
- **2.2** Usar las señales para parar un proceso, y saber cuándo usar SIGTERM y cuándo SIGKILL.
- **2.3** Capturar SIGTERM con `trap` para cerrar limpiamente.
- **2.4** Interpretar los códigos de salida, incluidos los de un proceso terminado por una señal.

Todo se ha comprobado con bash 5.3 en Ubuntu 26.04.

## Procesos

Un **proceso** es un programa en ejecución. Tiene un **PID**, un proceso padre (**PPID**), un usuario, un estado y sus ficheros abiertos. `ps` los muestra:

```text
$ sleep 5 & ps -o pid,ppid,stat,cmd -p $!
    PID    PPID STAT CMD
2184940 2184929 S    sleep 5
```

`S` es *dormido* (esperando algo, como un temporizador o una lectura), `R` en ejecución, `Z` *zombi* (terminado, pero su padre aún no ha recogido su código) y `T` detenido. Toda esa información sale de `/proc/PID`; `/proc/self` es el propio proceso que la lee:

```text
$ grep -E '^(Name|State|PPid)' /proc/self/status
Name:   cat
State:  R (running)
PPid:   2184929
```

| Comando | Para qué |
|---|---|
| `ps aux`, `ps -ef` | Todos los procesos |
| `pgrep -a nombre` | Buscar por nombre |
| `top`, `htop` | Consumo en tiempo real |
| `comando &`, `jobs`, `fg` | Lanzar en segundo plano y recuperarlo |
| `$!` | PID del último proceso lanzado en segundo plano |

## Señales

Una **señal** es un aviso que el núcleo entrega a un proceso. Las más usadas:

| Señal | Número | Uso | ¿Se puede capturar? |
|---|---|---|---|
| `SIGTERM` | 15 | Petición de terminar; la que envía `kill` por defecto | Sí |
| `SIGINT` | 2 | Ctrl+C en la terminal | Sí |
| `SIGHUP` | 1 | Se cerró la terminal; muchos servicios la usan para recargar la configuración | Sí |
| `SIGKILL` | 9 | Matar en el acto | **No** |

El orden correcto para parar un proceso es **primero SIGTERM**, darle unos segundos para que cierre conexiones y guarde lo pendiente, y **solo si no termina, SIGKILL**. Es lo que hacen `systemctl stop` y `docker stop` (10 segundos de espera por defecto).

```mermaid
sequenceDiagram
    participant G as systemctl o docker stop
    participant P as Proceso
    G->>P: SIGTERM
    Note over P: con trap: cierra conexiones y sale con 0
    alt termina a tiempo
        P-->>G: sale
    else sigue vivo tras el plazo
        G->>P: SIGKILL
        Note over P: muere sin poder reaccionar (137)
    end
```

```nodos
G:
  titulo: Quien para el proceso
  texto: Envía SIGTERM, espera un plazo y, si hace falta, SIGKILL. En Docker el plazo por defecto es de 10 segundos.
P:
  concepto: senal
```

## Cerrar limpiamente con trap

Un servicio en bash que captura SIGTERM:

```bash
#!/usr/bin/env bash
trap 'echo "SIGTERM recibido: cierro conexiones y salgo"; exit 0' TERM
echo "servicio en marcha, PID $$"
while true; do sleep 0.2; done
```

Al enviarle `kill -TERM`, en la prueba:

```text
servicio en marcha, PID 2184931
SIGTERM recibido: cierro conexiones y salgo
código tras SIGTERM con trap: 0
```

En un contenedor, el proceso principal es el **PID 1** de su espacio de nombres, y a ese proceso solo le llegan las señales para las que ha instalado un manejador, salvo SIGKILL y SIGSTOP. Si la aplicación no captura SIGTERM, no termina y acaba recibiendo SIGKILL tras el plazo. Por eso conviene la forma *exec* del `CMD` en el Dockerfile (tema de contenedores) y que la aplicación trate SIGTERM.

## Códigos de salida

Todo proceso termina con un **código de salida**: 0 es éxito y cualquier otro valor, fallo. La shell lo deja en `$?`. Si el proceso muere por una señal, la shell informa **128 más el número de la señal**:

```text
sleep tras SIGTERM, sin trap:  143   (128 + 15)
sleep tras SIGKILL:            137   (128 + 9)
```

Un 137 en un contenedor suele significar que lo ha matado el sistema por **falta de memoria** (OOM) o un `docker kill`; un 143, que se paró de forma ordenada.

Algunos programas usan códigos distintos de 1 con significado propio: `grep` devuelve 1 si no encuentra coincidencias y 2 si hay un error. En la prueba, `grep -q zzz /etc/hostname` devolvió 1.

## Puntos clave

- Un proceso tiene PID, padre, estado y descriptores; `/proc/PID` lo describe y `ps` lo muestra.
- SIGTERM pide terminar y se puede capturar; SIGKILL mata sin aviso y no se puede capturar.
- Para parar algo: SIGTERM, un plazo y solo después SIGKILL.
- `trap '…' TERM` permite cerrar limpiamente; el PID 1 de un contenedor debe tratar SIGTERM.
- 0 es éxito; muerto por señal es 128 más la señal: 143 por SIGTERM, 137 por SIGKILL.
- Lee el código de cada programa: `grep` devuelve 1 cuando no encuentra nada.

## Referencias

- Linux, [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html), [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html), [proc(5)](https://man7.org/linux/man-pages/man5/proc.5.html) y [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html).
- Bash, [Bash Reference Manual: Exit Status](https://tiswww.case.edu/php/chet/bash/bashref.html#Exit-Status).
