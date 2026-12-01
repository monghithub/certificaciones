# Servicios y registros

## Objetivos de aprendizaje

- **5.1** Escribir una unidad de systemd para un servicio y controlarlo con systemctl.
- **5.2** Configurar el reinicio automático y entender sus límites.
- **5.3** Consultar los registros con journalctl.
- **5.4** Diagnosticar problemas de disco y memoria, incluido un fichero borrado que sigue ocupando espacio.

Las pruebas usan systemd en Ubuntu 26.04, con una unidad **transitoria** de usuario creada con `systemd-run --user`, que no deja ficheros en el sistema.

## Una unidad de servicio

**systemd** arranca y vigila los servicios. Cada uno se describe en una **unidad**, un fichero `.service`:

```ini
[Unit]
Description=API de catálogo
After=network-online.target
Wants=network-online.target

[Service]
User=app
WorkingDirectory=/opt/catalogo
EnvironmentFile=/etc/catalogo/entorno
ExecStart=/usr/bin/java -jar /opt/catalogo/catalogo.jar
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

| Directiva | Para qué |
|---|---|
| `User=` | No ejecutar como root |
| `EnvironmentFile=` | La configuración y los secretos, fuera de la unidad (con permisos 600) |
| `ExecStart=` | El proceso principal, con ruta absoluta |
| `Restart=on-failure` | Reiniciarlo si termina con error o lo mata una señal |
| `WantedBy=multi-user.target` | Arrancarlo con el sistema al hacer `enable` |

Las unidades del sistema van en `/etc/systemd/system/`, y las de un usuario, en `~/.config/systemd/user/`.

| Comando | Para qué |
|---|---|
| `systemctl daemon-reload` | Releer las unidades tras editarlas |
| `systemctl enable --now catalogo` | Activar al arranque y arrancar ya |
| `systemctl status catalogo` | Estado, PID y últimas líneas del registro |
| `systemctl restart` / `stop` | Reiniciar o parar (con SIGTERM y un plazo, lección 2) |
| `systemctl --user …` | Lo mismo con los servicios del usuario, sin root |

## Reinicios y su límite

Un servicio que falla al arrancar no debe reiniciarse sin fin. Con `Restart=on-failure`, `RestartSec=1` y un límite de 3 arranques en 30 segundos (`StartLimitBurst=3`, `StartLimitIntervalSec=30`), la unidad de prueba, que salía siempre con el código 3, hizo esto:

```text
arranco a las 02:41:11
curso-demo.service: Main process exited, code=exited, status=3/NOTIMPLEMENTED
curso-demo.service: Scheduled restart job, restart counter is at 1.
arranco a las 02:41:12
…
curso-demo.service: Scheduled restart job, restart counter is at 3.
curso-demo.service: Start request repeated too quickly.
curso-demo.service: Failed with result 'exit-code'.
```

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Activo: systemctl start
    Activo --> Reiniciando: sale con error
    Reiniciando --> Activo: tras RestartSec
    Reiniciando --> Fallido: supera StartLimitBurst
    Activo --> Parado: systemctl stop
    Fallido --> Activo: reset-failed y start
```

```nodos
Activo:
  concepto: systemd
Reiniciando:
  titulo: Reiniciando
  texto: Restart=on-failure vuelve a arrancarlo tras RestartSec. La prueba se reinició tres veces, una por segundo.
Fallido:
  titulo: Fallido
  texto: Al superar el límite, systemd deja de intentarlo con «Start request repeated too quickly». Hay que corregir la causa, no subir el límite.
Parado:
  titulo: Parado
  texto: Con systemctl stop, systemd envía SIGTERM y, si no termina a tiempo, SIGKILL.
```

## Registros con journalctl

systemd recoge la salida estándar y de errores de cada servicio en el **journal**. No hace falta que la aplicación escriba ficheros de registro: basta con que escriba en stdout.

| Comando | Para qué |
|---|---|
| `journalctl -u catalogo` | Registros de una unidad |
| `journalctl -u catalogo -f` | Seguirlos en directo |
| `journalctl -u catalogo --since "1 hour ago"` | Desde un momento |
| `journalctl -u catalogo -p err` | Solo errores o peor |
| `journalctl -u catalogo -b` | Solo desde el último arranque |
| `journalctl -u catalogo -o cat` | Solo el mensaje, sin fecha ni equipo |
| `journalctl --user -u …` | Las unidades del usuario |

## Disco y memoria

| Pregunta | Comando |
|---|---|
| ¿Cuánto espacio queda en cada sistema de ficheros? | `df -h` |
| ¿Qué ocupa tanto en este directorio? | `du -sh * \| sort -h` |
| ¿Cuánta memoria hay libre? | `free -h` (mira la columna `available`) |
| ¿Qué ficheros tiene abiertos un proceso? | `lsof -p PID` |

Un caso que confunde: `df` dice que el disco está lleno, pero `du` no encuentra qué ocupa el espacio. Suele ser un fichero **borrado que un proceso sigue teniendo abierto**: el espacio no se libera hasta que lo cierra. En la prueba, con un fichero de 50 MB abierto por `tail -f`:

```text
$ rm grande.log
$ lsof -p PID | grep deleted
6r  52428800  …/grande.log (deleted)
```

Al terminar `tail`, el fichero desapareció del todo. Por eso, para vaciar un registro que un servicio tiene abierto, se trunca (`: > fichero.log`) en lugar de borrarlo, o se reinicia el servicio.

## Puntos clave

- Una unidad `.service` describe cómo arrancar el servicio: `User=`, `ExecStart=`, `Restart=` y `WantedBy=`.
- Tras editar una unidad, `daemon-reload`; para activarla al arranque, `enable --now`.
- `Restart=on-failure` reinicia, y `StartLimitBurst` evita un bucle de reinicios: ante «Start request repeated too quickly», corrige la causa.
- El journal recoge la salida de cada servicio: `journalctl -u nombre -f`, `--since`, `-p err`.
- `df -h`, `du -sh` y `free -h` responden a las preguntas básicas de disco y memoria.
- Si `df` y `du` no cuadran, busca ficheros borrados pero abiertos con `lsof`.

## Referencias

- systemd, [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html), [systemd.unit](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html) y [systemd-run](https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html).
- systemd, [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html).
- Linux, [df(1)](https://man7.org/linux/man-pages/man1/df.1.html) y [lsof(8)](https://man7.org/linux/man-pages/man8/lsof.8.html).
