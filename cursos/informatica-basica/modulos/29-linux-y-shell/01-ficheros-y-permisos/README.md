# Ficheros y permisos

## Objetivos de aprendizaje

- **1.1** Orientarse en la jerarquía de directorios de Linux.
- **1.2** Leer y cambiar permisos en notación simbólica y octal.
- **1.3** Explicar umask y por qué un fichero nuevo nace con unos permisos concretos.
- **1.4** Reconocer los permisos especiales: setuid y el bit pegajoso de `/tmp`.

Todo se ha comprobado en Ubuntu 26.04 con bash 5.3. Los mensajes del sistema aparecen en español porque es el idioma configurado.

## Dónde está cada cosa

La **jerarquía estándar de ficheros** (FHS) fija para qué sirve cada directorio:

| Directorio | Contenido |
|---|---|
| `/etc` | Configuración del sistema y de los servicios |
| `/usr/bin`, `/usr/lib` | Programas y bibliotecas instalados por el sistema de paquetes |
| `/usr/local` | Lo que instalas a mano, fuera de los paquetes |
| `/var` | Datos que cambian: registros (`/var/log`), colas, bases de datos |
| `/tmp` | Temporales, compartidos por todos los usuarios |
| `/home/usuario` | Los datos de cada usuario |
| `/opt` | Paquetes de terceros completos |
| `/proc`, `/sys` | Ficheros virtuales con información del núcleo y de los procesos |

En Linux «todo es un fichero»: `/proc/self/status` muestra el estado del proceso que lo lee, y `/dev/null` descarta lo que se le escribe.

## Permisos

Cada fichero tiene un **propietario**, un **grupo** y tres juegos de permisos: para el propietario (u), el grupo (g) y el resto (o).

```text
-rw-r----- 1 root shadow 1355 … /etc/shadow
│└┬┘└┬┘└┬┘
│ │  │  └ resto: nada
│ │  └ grupo shadow: leer
│ └ propietario root: leer y escribir
└ tipo: - fichero, d directorio, l enlace simbólico
```

| Permiso | En un fichero | En un directorio |
|---|---|---|
| `r` (4) | Leer el contenido | Listar los nombres |
| `w` (2) | Modificarlo | Crear, borrar y renombrar entradas |
| `x` (1) | Ejecutarlo | Entrar y acceder a lo que contiene |

En **octal**, cada juego suma sus valores: `rwx` = 7, `r-x` = 5, `r--` = 4. `640` es `rw-r-----`.

```bash
chmod u+x despliega.sh     # simbólico: añade ejecución al propietario
chmod 640 config.yml       # octal: rw-r-----
chown app:app datos/       # cambia propietario y grupo (normalmente requiere root)
```

Un script sin permiso de ejecución, en la prueba:

```text
$ ./s.sh
./s.sh: Permiso denegado
$ chmod u+x s.sh && ./s.sh
hola
```

Para **borrar** un fichero lo que cuenta es el permiso de escritura del **directorio**, no del fichero: borrar es quitar una entrada del directorio.

## umask

Los ficheros nuevos no nacen con todos los permisos: el proceso tiene una **umask** que les quita bits. Los ficheros parten de 666 y los directorios de 777:

| umask | Fichero nuevo | Directorio nuevo |
|---|---|---|
| `022` (la habitual) | `644` `rw-r--r--` | `755` `rwxr-xr-x` |
| `077` | `600` `rw-------` | `700` `rwx------` |

Es lo que se obtuvo en la prueba creando ficheros con cada umask. Para ficheros con secretos, como un `.env`, se crea el fichero con `umask 077` activo o se aplica `chmod 600` justo después.

## Permisos especiales

| Permiso | Ejemplo real | Efecto |
|---|---|---|
| **setuid** (`s` en el propietario, 4000) | `/usr/bin/passwd`: `-rwsr-xr-x`, 4755 | Se ejecuta con la identidad del propietario (root), así un usuario normal puede cambiar su contraseña en `/etc/shadow` |
| **setgid** (`s` en el grupo, 2000) | Directorios compartidos | Los ficheros nuevos heredan el grupo del directorio |
| **Bit pegajoso** (`t`, 1000) | `/tmp`: `drwxrwxrwt`, 1777 | Todos pueden crear, pero cada uno solo borra lo suyo |

```mermaid
flowchart LR
    U["<b>Usuario ana</b><br/>ejecuta passwd"]
    P["<b>/usr/bin/passwd</b><br/>rwsr-xr-x, propietario root"]
    S[("<b>/etc/shadow</b><br/>rw-r-----, root")]
    U -->|"lanza"| P
    P -->|"escribe como root"| S
    U -.-x|"sin permiso directo"| S
    class U actor
    class P aviso
    class S dato
    class P foco
```

```nodos
U:
  titulo: Usuario normal
  texto: No puede leer ni escribir /etc/shadow, donde están los resúmenes de las contraseñas.
P:
  concepto: setuid
S:
  concepto: permisos-unix
```

Un programa setuid de root es un riesgo: cualquier fallo en él da privilegios de root. Por eso son muy pocos y están muy revisados. Nunca se pone setuid a un script propio.

## Puntos clave

- `/etc` es configuración, `/var` datos que cambian, `/usr` programas del sistema y `/tmp` temporales compartidos.
- Permisos `rwx` para propietario, grupo y resto; en octal, 4 + 2 + 1.
- En un directorio, `x` permite entrar y `w` crear o borrar entradas; borrar depende del directorio, no del fichero.
- La umask quita permisos a lo nuevo: con 022 salen 644 y 755; con 077, 600 y 700.
- setuid ejecuta con la identidad del propietario (`passwd`); el bit pegajoso de `/tmp` impide borrar lo ajeno.
- Para secretos: `chmod 600`, o crear el fichero con `umask 077`.

## Referencias

- Linux Foundation, [Filesystem Hierarchy Standard 3.0](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html).
- Linux, [chmod(1)](https://man7.org/linux/man-pages/man1/chmod.1.html) y [umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html).
