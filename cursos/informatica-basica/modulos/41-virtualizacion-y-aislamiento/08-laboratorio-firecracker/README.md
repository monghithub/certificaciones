# Laboratorio: Firecracker paso a paso

## Objetivos de aprendizaje

- **8.1** Preparar un anfitrión aislado y los ficheros que necesita una microVM.
- **8.2** Arrancar una microVM con la API y con un fichero de configuración.
- **8.3** Darle red, límites y canales de comunicación sin exponer el anfitrión.
- **8.4** Crear y restaurar una instantánea sin duplicar estado ni dañar el disco.
- **8.5** Encerrar Firecracker con el jailer y comprobar que el encierro funciona.

> ⚠️ **Manual sin ejecutar.** Está escrito a partir de la documentación oficial de Firecracker 1.18, pero sus órdenes **no se han probado**. Los resultados se dan como «lo que debes ver», sin cifras medidas. La práctica de la lección 5, más corta, sí se ejecutó.

## Antes de empezar

### Qué vas a montar

```mermaid
flowchart LR
    subgraph H["<b>Anfitrión</b>"]
        A["<b>Operador</b><br/>curl y ssh"]
        F["<b>Firecracker</b><br/>un proceso por microVM"]
        K["<b>KVM</b><br/>/dev/kvm"]
        D["<b>Ficheros</b><br/>núcleo y discos"]
        T["<b>tap0</b><br/>172.16.0.1"]
    end
    G["<b>Invitado</b><br/>172.16.0.2"]
    A -->|socket de la API| F
    F --> K
    F --> D
    K --> G
    G --> T
    A -->|ssh| T
    class A actor
    class F,K componente
    class D dato
    class T servicio
    class G aviso
    class H capa
    class F foco
```

```nodos
H:
  titulo: Anfitrión
  texto: El Linux donde se ejecuta Firecracker. Conviene que sea desechable.
A:
  titulo: Operador
  texto: Tú, en una terminal. Configuras la microVM por la API y entras en ella por SSH.
F:
  concepto: firecracker
K:
  concepto: kvm
D:
  titulo: Ficheros
  texto: Un núcleo sin comprimir y una o varias imágenes de disco. Firecracker no los descarga ni los gestiona.
T:
  concepto: interfaz-tap
G:
  titulo: Invitado
  texto: Un Ubuntu mínimo con su propio núcleo. Se trata como no fiable.
```

| Fase | Qué haces | Qué aprendes |
|---|---|---|
| 0 | Encapsularlo en una VM | Cómo no tocar el cortafuegos |
| 1 | Preparar el anfitrión | Qué permisos hacen falta |
| 2 | Conseguir núcleo y disco | Que no hay imágenes OCI |
| 3 | Arrancar con la API | El orden configurar → arrancar |
| 4 | Arrancar con un fichero | Cómo hacerlo repetible |
| 5 | Red y salida a Internet | Quién filtra el tráfico |
| 6 | Límites, métricas, vsock y MMDS | Controlar y comunicar |
| 7 | Instantáneas | Qué se clona |
| 8 | Jailer | Cómo se usa en producción |
| 9 | Limpiar | Dejar el anfitrión como estaba |

### Dónde hacerlo

| Situación | ¿Conviene? |
|---|---|
| VM con **virtualización anidada** | **Sí, es lo recomendado**: no toca el cortafuegos de tu equipo (fase 0) |
| Equipo Linux x86_64 solo para pruebas | Sí, directamente |
| Servidor con otros servicios (Docker, web…) | Sí, dentro de la VM de la fase 0 |
| Ordenador sin `/dev/kvm` | No |

El manual usa **x86_64**. En ARM cambian el núcleo y los argumentos de arranque.

**Requisitos:** `curl`, `jq`, `tar`, `squashfs-tools`, `e2fsprogs`, `openssh-client`, `iproute2`, `nftables`, `iputils-ping`, `procps` y `socat` (1.7.4 o posterior). En Debian o Ubuntu se instalan con `apt` y esos mismos nombres.

## Fase 0. Encapsular el laboratorio

Las fases de red crean interfaces, activan el reenvío y añaden reglas al cortafuegos. Para que nada de eso ocurra en tu equipo, haz el laboratorio **dentro de una máquina virtual con red en modo usuario**: todo queda en ella.

```mermaid
flowchart TB
    subgraph E["<b>Tu equipo</b><br/>cortafuegos sin cambios"]
        Q["<b>QEMU</b><br/>proceso normal, red de usuario"]
        subgraph V["<b>VM del laboratorio</b><br/>tap0, reglas y reenvío"]
            F["<b>Firecracker</b>"]
            M["<b>MicroVM</b>"]
        end
    end
    Q --> V
    F --> M
    class Q,F componente
    class E,V capa
    class M aviso
    class F foco
```

```nodos
E:
  titulo: Tu equipo
  texto: Solo ejecuta QEMU y abre un puerto local para entrar por SSH.
Q:
  concepto: qemu
V:
  titulo: VM del laboratorio
  texto: Un Debian desechable. Aquí van la interfaz TAP, las reglas de nftables y el reenvío de paquetes.
F:
  concepto: firecracker
M:
  concepto: microvm
```

| | VM con QEMU y red de usuario | Contenedor Docker | Directamente en tu equipo |
|---|---|---|---|
| Cortafuegos de tu equipo | No se toca | Tú no lo tocas; Docker gestiona su red | Se cambia en la fase 5 |
| Fases | Todas | 1 a 7 | Todas |
| Aislamiento | Núcleo propio | Comparte núcleo | Ninguno |
| Limpieza | Borrar un directorio | Borrar el contenedor y el volumen | La fase 9 completa |
| Inconveniente | Más lenta: virtualización anidada | El jailer pide casi todos los privilegios | Afecta a otros servicios |

### Camino recomendado: una VM

**1. Comprueba la virtualización anidada.** Debe salir `1` o `Y`:

```bash
cat /sys/module/kvm_amd/parameters/nested /sys/module/kvm_intel/parameters/nested 2>/dev/null
```

**2. Instala QEMU** y da a tu usuario acceso a `/dev/kvm` (el grupo se aplica al volver a entrar):

```bash
sudo apt install qemu-system-x86 qemu-utils genisoimage
sudo usermod -aG kvm "$USER"
```

**3. Prepara el disco.** Se usa la imagen oficial de Debian 13 para la nube, y un segundo disco con tu clave SSH que lee cloud-init:

```bash
mkdir -p ~/vm-fc && cd ~/vm-fc
D=https://cloud.debian.org/images/cloud/trixie/latest; I=debian-13-genericcloud-amd64.qcow2
curl -fsSLO "$D/$I"
curl -fsSL "$D/SHA512SUMS" | grep " $I\$" | sha512sum -c
qemu-img create -f qcow2 -b "$I" -F qcow2 lab.qcow2 20G
ssh-keygen -t ed25519 -f clave-vm -N ""
cat > user-data <<EOF
#cloud-config
users:
  - name: lab
    shell: /bin/bash
    sudo: ALL=(ALL) NOPASSWD:ALL
    ssh_authorized_keys: ["$(cat clave-vm.pub)"]
EOF
printf 'instance-id: lab-fc\nlocal-hostname: lab-fc\n' > meta-data
genisoimage -output semilla.iso -volid cidata -joliet -rock user-data meta-data
```

**4. Arranca la VM:**

```bash
cd ~/vm-fc
qemu-system-x86_64 -enable-kvm -cpu host -smp 4 -m 4G -nographic \
  -drive file=lab.qcow2,if=virtio \
  -drive file=semilla.iso,if=virtio,format=raw,readonly=on \
  -nic user,model=virtio-net-pci,hostfwd=tcp:127.0.0.1:2222-:22
```

`-cpu host` ofrece a la VM la virtualización de tu CPU. El puerto 2222 solo escucha en tu propio equipo.

**5. Entra** desde otra terminal y comprueba que dentro hay KVM:

```bash
cd ~/vm-fc
ssh -i clave-vm -p 2222 -o UserKnownHostsFile=known_hosts lab@127.0.0.1
ls -l /dev/kvm
```

**A partir de aquí, sigue el manual dentro de la VM.** Las terminales A, B y C son tres sesiones SSH.

> **La red de usuario no es un cortafuegos.** La VM puede llegar a tu equipo y a tu red local. La regla `drop` de la fase 5 frena a la **microVM**, no a la VM. Cuando hayas descargado todo, puedes apagarla y volver a arrancarla con `-nic user,model=virtio-net-pci,restrict=on,hostfwd=tcp:127.0.0.1:2222-:22`: queda sin salida y conserva el SSH. A cambio, no funcionará la salida a Internet de la fase 5.

Con la red de usuario, un `ping` a Internet puede fallar aunque haya conexión: compruébala con `curl`.

### Alternativa rápida: un contenedor

Sirve para las fases 1 a 7 y necesita `/dev/kvm` en el anfitrión. El contenedor tiene su propia red, y las reglas se quedan en ella:

```bash
docker run --rm -it --name lab-fc --device /dev/kvm --device /dev/net/tun \
  --cap-add NET_ADMIN --sysctl net.ipv4.ip_forward=1 \
  -v lab-fc:/root/lab-fc debian:13 bash
```

- Instala los requisitos y `sudo`, porque la imagen no los trae. Las otras terminales se abren con `docker exec -it lab-fc bash`.
- Omite la línea que escribe en `ip_forward` (ya vale 1) y el apartado «Si tienes Docker».
- **No uses `--privileged`** para poder hacer la fase 8: perderías el aislamiento que buscabas.

### Limpieza

| Camino | Orden |
|---|---|
| VM | `sudo poweroff` dentro; después, borrar `~/vm-fc` |
| Contenedor | Salir con `exit`; después, `docker volume rm lab-fc` |

Con cualquiera de los dos, **la fase 9 no hace falta** en tu equipo. Solo queda deshacer el permiso de KVM si no lo necesitas.

## Fase 1. Preparar el anfitrión

Comprueba que tu usuario puede usar KVM:

```bash
ls -l /dev/kvm
[ -r /dev/kvm ] && [ -w /dev/kvm ] && echo OK || echo FALTA
```

Si sale `FALTA`, da acceso a tu usuario. **Elige una** de las dos opciones:

```bash
sudo setfacl -m u:"$USER":rw /dev/kvm    # opción A: necesita el paquete acl; puede perderse al reiniciar
sudo usermod -aG kvm "$USER"             # opción B: permanente; cierra la sesión y vuelve a entrar
```

Con acceso a `/dev/kvm`, Firecracker **no necesita root**. La guía oficial usa `sudo` por comodidad.

Crea el directorio y un fichero de entorno que cargarás en **cada** terminal:

```bash
mkdir -p ~/lab-fc && cd ~/lab-fc
cat > entorno.sh <<'EOF'
cd ~/lab-fc
PATH=$PATH:/usr/sbin:/sbin     # en Debian, mkfs y e2fsck están ahí
V=v1.18.0
SOCK=$PWD/fc.sock
# api MÉTODO RUTA [JSON]: muestra la respuesta y el código HTTP
api() {
  curl -sS -w '\n%{http_code}\n' --unix-socket "$SOCK" -X "$1" \
    -H 'Content-Type: application/json' ${3:+-d "$3"} "http://localhost$2"
}
# invitado [ORDEN]: entra por SSH en la microVM
invitado() {
  ssh -i clave -o StrictHostKeyChecking=accept-new \
    -o UserKnownHostsFile=known_hosts root@172.16.0.2 "$@"
}
EOF
. ./entorno.sh
```

Trabajarás con dos terminales: la **A**, donde se queda Firecracker mostrando la consola del invitado, y la **B**, para lo demás.

## Fase 2. Conseguir los ficheros

### El programa

```bash
B=https://github.com/firecracker-microvm/firecracker/releases/download/$V
curl -fsSLO "$B/firecracker-$V-x86_64.tgz"
curl -fsSL "$B/firecracker-$V-x86_64.tgz.sha256.txt" | sha256sum -c
tar -xzf "firecracker-$V-x86_64.tgz"
cp "release-$V-x86_64/firecracker-$V-x86_64" firecracker
cp "release-$V-x86_64/jailer-$V-x86_64" jailer
./firecracker --version
```

`sha256sum` debe responder `OK`. El jailer tiene que ser **de la misma versión** que Firecracker.

### El núcleo y el disco

Son los que usa la integración continua del proyecto: sirven para aprender, **no para producción**.

```bash
S3=https://s3.amazonaws.com/spec.ccfc.min
P=$(curl -fsSL "$S3?list-type=2&prefix=firecracker-ci/&delimiter=/" \
  | grep -oP '(?<=<Prefix>)firecracker-ci/[0-9]{8}-[^/]+/(?=</Prefix>)' | sort | tail -1)
K=$(curl -fsSL "$S3?list-type=2&prefix=${P}x86_64/vmlinux-" \
  | grep -oP "(?<=<Key>)${P}x86_64/vmlinux-[0-9]+\.[0-9]+\.[0-9]{1,3}(?=</Key>)" | sort -V | tail -1)
U=$(curl -fsSL "$S3?list-type=2&prefix=${P}x86_64/ubuntu-" \
  | grep -oP "(?<=<Key>)${P}x86_64/ubuntu-[0-9]+\.[0-9]+\.squashfs(?=</Key>)" | sort -V | tail -1)
echo "núcleo: $K"; echo "disco: $U"      # ninguno debe salir vacío
curl -fsSLo vmlinux "$S3/$K"
curl -fsSLo ubuntu.squashfs "$S3/$U"
sha256sum vmlinux ubuntu.squashfs > descargado.sha256   # para saber qué usaste
```

Prepara el disco con tu clave SSH dentro:

```bash
unsquashfs -d raiz ubuntu.squashfs
ssh-keygen -t ed25519 -f clave -N ""
cp clave.pub raiz/root/.ssh/authorized_keys
sudo chown -R root:root raiz
truncate -s 1G rootfs.ext4
sudo mkfs.ext4 -F -d raiz rootfs.ext4
e2fsck -fn rootfs.ext4                  # no debe encontrar errores
cp --sparse=always rootfs.ext4 rootfs.limpio.ext4   # para volver a empezar
```

> **¿Y si quiero partir de un contenedor?** Firecracker no entiende imágenes OCI. Puedes volcar su sistema de ficheros en un `ext4`, pero además necesita un programa `init`, que muchas imágenes no llevan.

**Punto de control:** tienes `firecracker`, `jailer`, `vmlinux`, `rootfs.ext4` y `clave`.

## Fase 3. Arrancar con la API

**Terminal A:**

```bash
. ~/lab-fc/entorno.sh
rm -f "$SOCK"
./firecracker --api-sock "$SOCK"
```

Se queda esperando: el proceso existe, pero la microVM aún no.

**Terminal B:**

```bash
. ~/lab-fc/entorno.sh
api GET /
api PUT /boot-source '{"kernel_image_path":"vmlinux","boot_args":"console=ttyS0 reboot=k panic=1"}'
api PUT /drives/rootfs '{"drive_id":"rootfs","path_on_host":"rootfs.ext4","is_root_device":true,"is_read_only":false}'
api PUT /machine-config '{"vcpu_count":2,"mem_size_mib":256}'
api PUT /actions '{"action_type":"InstanceStart"}'
```

Cada `PUT` correcto responde `204`. En la terminal A debe aparecer el arranque de Linux y una petición de usuario. Entra con `root` y contraseña `root`.

| Argumento de arranque | Para qué |
|---|---|
| `console=ttyS0` | Mostrar la consola en la terminal A |
| `reboot=k` | Reiniciar con el teclado emulado, que Firecracker sabe atender |
| `panic=1` | Reiniciar un segundo después de un fallo del núcleo |

**Experimentos:**

1. Compara `uname -r` dentro y fuera: son núcleos distintos. En un contenedor serían el mismo.
2. Repite `InstanceStart`: debe devolver un error, porque solo se puede hacer una vez.
3. Ejecuta `reboot` en el invitado. Firecracker **termina** en lugar de reiniciar: no gestiona la energía del invitado.

## Fase 4. Arrancar con un fichero

La misma configuración, escrita una vez. Añade la red, un segundo disco con límite, registro, métricas, vsock y MMDS, que usarás en las fases 5 y 6.

```bash
truncate -s 128M datos.ext4 && mkfs.ext4 -F datos.ext4
cat > vm.json <<'EOF'
{
  "boot-source": {
    "kernel_image_path": "vmlinux",
    "boot_args": "console=ttyS0 reboot=k panic=1"
  },
  "machine-config": { "vcpu_count": 2, "mem_size_mib": 256 },
  "drives": [
    { "drive_id": "rootfs", "path_on_host": "rootfs.ext4",
      "is_root_device": true, "is_read_only": false },
    { "drive_id": "datos", "path_on_host": "datos.ext4",
      "is_root_device": false, "is_read_only": false,
      "rate_limiter": { "bandwidth": { "size": 10485760, "refill_time": 1000 } } }
  ],
  "network-interfaces": [
    { "iface_id": "net1", "guest_mac": "06:00:AC:10:00:02", "host_dev_name": "tap0" }
  ],
  "vsock": { "guest_cid": 3, "uds_path": "./v.sock" },
  "mmds-config": { "version": "V2", "network_interfaces": ["net1"], "ipv4_address": "169.254.170.2" },
  "logger": { "log_path": "fc.log", "level": "Info", "show_level": true },
  "metrics": { "metrics_path": "fc.metrics" }
}
EOF
jq empty vm.json && echo "JSON correcto"
touch fc.log fc.metrics
```

**Todavía no lo arranques:** falta crear `tap0`. Con `--config-file`, Firecracker configura **y arranca** en un solo paso.

## Fase 5. Red

### Hablar con el anfitrión

```bash
sudo ip tuntap add dev tap0 mode tap user "$(id -u)" group "$(id -g)"
sudo ip addr add 172.16.0.1/30 dev tap0
sudo ip link set tap0 up
```

La red `/30` tiene dos direcciones útiles: `.1` para el anfitrión y `.2` para el invitado. No debe coincidir con otra red de tu equipo (compruébalo con `ip route`; Docker usa redes de ese rango).

¿De dónde saca el invitado su dirección? Un script de **esta imagen** la calcula a partir de la MAC: `AC:10:00:02` en hexadecimal es `172.16.0.2`. Con otra imagen tendrías que configurarla tú.

**Terminal A:**

```bash
. ~/lab-fc/entorno.sh
rm -f "$SOCK" v.sock
./firecracker --api-sock "$SOCK" --config-file vm.json
```

**Terminal B:**

```bash
ping -c 2 172.16.0.2
invitado 'hostname; ip -br addr; lsblk'
```

En `lsblk` deben verse dos discos: `vda` (el sistema) y `vdb` (los datos).

### Salir a Internet (opcional)

> **Cuidado.** Esta parte cambia el cortafuegos del sistema donde la ejecutes: hazla dentro de la VM de la fase 0. Además, la guía oficial de inicio ejecuta `iptables -P FORWARD ACCEPT`, que abre el reenvío de **todo** el equipo: aquí no se usa.

```bash
SAL=$(ip -j route list default | jq -r '.[0].dev'); echo "salida: $SAL"
cat /proc/sys/net/ipv4/ip_forward | tee ip_forward.antes   # para la fase 9
echo 1 | sudo tee /proc/sys/net/ipv4/ip_forward
sudo nft add table ip firecracker
sudo nft 'add chain ip firecracker postrouting { type nat hook postrouting priority srcnat; policy accept; }'
sudo nft 'add chain ip firecracker filtro { type filter hook forward priority filter; policy accept; }'
sudo nft add rule ip firecracker postrouting ip saddr 172.16.0.2 oifname "$SAL" counter masquerade
# primero se prohíbe la red local y después se permite salir
sudo nft 'add rule ip firecracker filtro iifname tap0 ip daddr { 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16 } counter drop'
sudo nft add rule ip firecracker filtro iifname tap0 oifname "$SAL" counter accept
```

Y en el invitado, la ruta y el DNS:

```bash
invitado 'ip route replace default via 172.16.0.1 dev eth0'
invitado "echo 'nameserver 8.8.8.8' > /etc/resolv.conf"
invitado 'curl -sI https://example.com | head -1'
```

**Si no usas la VM y tienes Docker**, es probable que no salga: Docker pone la política de reenvío en `DROP`, y un `accept` en nuestra tabla **no anula** un descarte de otra. Hay que permitirlo en la cadena que Docker reserva para eso:

```bash
sudo iptables -I DOCKER-USER -i tap0 -o "$SAL" -j ACCEPT
sudo iptables -I DOCKER-USER -i "$SAL" -o tap0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
```

**Comprueba el filtro:** desde el invitado, la dirección de tu *router* no debe responder. Firecracker **no filtra**: si quitas la regla `drop`, el invitado llega a tu red local.

La regla tampoco protege los servicios **del propio anfitrión**: `172.16.0.1` llega por la cadena `input`, no por `forward`.

## Fase 6. Límites, métricas y canales

### Limitar el disco

`vdb` tiene un cubo de 10 MiB que se rellena cada 1 000 ms, es decir, unos 10 MiB/s:

```bash
invitado 'dd if=/dev/vdb of=/dev/null bs=1M count=100 iflag=direct'
invitado 'dd if=/dev/vda of=/dev/null bs=1M count=100 iflag=direct'
```

La primera orden debe tardar unos 10 segundos; la segunda, mucho menos. Las tarjetas de red admiten lo mismo con `rx_rate_limiter` y `tx_rate_limiter`.

### Leer las métricas

```bash
api PUT /actions '{"action_type":"FlushMetrics"}'
tail -1 fc.metrics | jq 'keys'
tail fc.log
```

Se escriben cada 60 segundos, o al pedirlo con `FlushMetrics`.

### Hablar sin red: vsock

**vsock** comunica anfitrión e invitado sin IP ni cortafuegos. En el anfitrión es un *socket* Unix. Comprueba antes que la imagen trae `socat`: `invitado 'command -v socat; ls /dev/vsock'`.

```bash
# terminal B: escucha en el puerto 52 del invitado
invitado 'socat VSOCK-LISTEN:52,fork -'
# terminal C: se conecta desde el anfitrión
. ~/lab-fc/entorno.sh
socat - UNIX-CONNECT:./v.sock
```

En la terminal C escribe `CONNECT 52` y pulsa Intro. Debe contestar `OK` y un número; lo que escribas después aparecerá en la B. Sal con Ctrl+C.

### Pasar datos: MMDS

**MMDS** es un servicio de metadatos que Firecracker responde él mismo: el tráfico no sale a la red.

```bash
api PUT /mmds '{"latest":{"meta-data":{"entorno":"laboratorio"}}}'
invitado 'bash -s' <<'EOF'
ip route replace 169.254.170.2 dev eth0
T=$(curl -s -X PUT http://169.254.170.2/latest/api/token -H 'X-metadata-token-ttl-seconds: 300')
curl -s http://169.254.170.2/latest/meta-data/entorno -H "X-metadata-token: $T"
EOF
```

Debe responder `laboratorio`. Repite el último `curl` sin la cabecera: la versión 2 exige el *token*.

| Canal | Úsalo para | Evítalo para |
|---|---|---|
| Red (TAP) | Servicios normales, Internet | Órdenes internas entre anfitrión e invitado |
| vsock | Agente dentro de la microVM | Comunicar dos microVM |
| MMDS | Configuración que recibe al arrancar | Secretos, si en el invitado hay código no fiable |

## Fase 7. Instantáneas

Deja una marca en la memoria del invitado (`/dev/shm`) y anota el identificador de arranque:

```bash
invitado 'head -c 16 /dev/urandom | base64 > /dev/shm/token; cat /dev/shm/token /proc/sys/kernel/random/boot_id'
```

**Congelar:**

```bash
api PATCH /vm '{"state":"Paused"}'
api PUT /snapshot/create '{"snapshot_type":"Full","snapshot_path":"foto.estado","mem_file_path":"foto.mem"}'
ls -lh foto.*
pkill -x firecracker                    # si no tienes otras microVM en marcha
cp --sparse=always rootfs.ext4 rootfs.foto.ext4
cp --sparse=always datos.ext4 datos.foto.ext4
```

El disco **no** va en la instantánea: por eso se copia después de parar el proceso y **antes** de restaurar.

**Restaurar.** En la terminal A, un proceso nuevo y **sin** fichero de configuración, porque la instantánea ya la contiene:

```bash
rm -f "$SOCK" v.sock
./firecracker --api-sock "$SOCK"
```

En la terminal B:

```bash
api PUT /snapshot/load '{"snapshot_path":"foto.estado","mem_backend":{"backend_path":"foto.mem","backend_type":"File"},"resume_vm":true}'
invitado 'cat /dev/shm/token /proc/sys/kernel/random/boot_id; date'
date
```

**Lo que debes ver:**

- El *token* y el `boot_id` son **los mismos**: no ha arrancado, ha continuado.
- El reloj del invitado va atrasado: sigue desde el momento de la foto.
- El almacén de MMDS está vacío: no se guarda. Tampoco la configuración de registro y métricas.

**Restaurar por segunda vez.** Para Firecracker, devuelve los discos a su estado (`cp --sparse=always rootfs.foto.ext4 rootfs.ext4`, y lo mismo con `datos`) y repite. El *token* vuelve a ser el mismo: **ese es el riesgo de los clones**.

> **Nunca** tengas dos microVM escribiendo en el mismo `rootfs.ext4`. Y no restaures con un disco más nuevo que la foto: el núcleo invitado cree que está como lo dejó y puede **corromperlo**.

| Uso de la instantánea | ¿Seguro según el proyecto? |
|---|---|
| Crearla, parar el original y restaurarla **una** vez | Sí |
| Crearla, seguir con el original y restaurarla además | Potencialmente inseguro |
| Restaurarla varias veces | Potencialmente inseguro |

Con VMGenID y un Linux 5.18 o posterior, el invitado renueva su generador aleatorio al reanudar. Los *tokens* e identificadores de **las aplicaciones** siguen duplicados.

## Fase 8. Jailer

Hasta aquí Firecracker se ejecuta como tu usuario, con acceso a todos tus ficheros. Cierra la microVM anterior (`reboot` en el invitado) y prepara la celda:

```bash
. ~/lab-fc/entorno.sh
sudo useradd --system --no-create-home --shell /usr/sbin/nologin fclab
ID=lab1; UIDJ=$(id -u fclab); GIDJ=$(id -g fclab)
R=/srv/jailer/firecracker/$ID/root
sudo mkdir -p "$R"
sudo cp vmlinux "$R/"
sudo cp --sparse=always rootfs.limpio.ext4 "$R/rootfs.ext4"
jq '{"boot-source": ."boot-source", "machine-config": ."machine-config", "drives": [.drives[0]]}' vm.json \
  | sudo tee "$R/vm.json"
sudo chown "$UIDJ:$GIDJ" "$R/rootfs.ext4"
sudo install -o root -g root -m 755 firecracker /usr/local/bin/firecracker
sudo install -o root -g root -m 755 jailer /usr/local/bin/jailer
```

Las rutas de `vm.json` ahora son **relativas a la celda**. La red se quita para no complicar el ejemplo: con ella, la interfaz TAP debería pertenecer a `fclab`. Los programas se instalan como root porque nadie sin privilegios debe poder modificar lo que el jailer ejecuta.

```bash
sudo /usr/local/bin/jailer --id "$ID" --exec-file /usr/local/bin/firecracker \
  --uid "$UIDJ" --gid "$GIDJ" \
  --cgroup-version 2 --cgroup memory.max=536870912 \
  --resource-limit no-file=1024 \
  -- --config-file vm.json
```

Lo que va después de `--` lo recibe Firecracker. El límite de 512 MiB deja margen sobre los 256 MiB del invitado; si fuese menor que lo que necesita, el núcleo mataría el proceso.

**Comprobar el encierro** (terminal B):

```bash
PID=$(pgrep -x firecracker); echo "$PID"         # debe salir uno solo
ps -o user,pid,args -p "$PID"                    # usuario fclab, no root
sudo ls /proc/$PID/root                          # solo la celda
grep -H Seccomp: /proc/$PID/task/*/status        # 2: filtros activos
cat /proc/$PID/cgroup                            # el cgroup del laboratorio
```

| Capa | Qué comprueba | Si no se cumple |
|---|---|---|
| Usuario | No es root | Revisa `--uid` y `--gid` |
| *Chroot* | No ve `/home` | No se ha lanzado con el jailer |
| seccomp | Valor `2` en cada hilo | ¿Se usó `--no-seccomp`? |
| cgroup | Límite de memoria | Revisa la versión de cgroups |

### Lo que falta para producción

- Un usuario y grupo **por instancia**, y una microVM por cliente o carga.
- Consola serie desactivada (`8250.nr_uarts=0`) y registros con tamaño limitado: el invitado puede llenarlos.
- Filtrado de red en el anfitrión y límites de disco y red.
- Núcleos con soporte vigente y microcódigo al día. Con clientes distintos, sin SMT ni KSM.
- Un vigilante que termine los procesos que no respondan.

## Fase 9. Limpiar

Si usaste la fase 0, basta con su limpieza. Si no, apaga antes la microVM. **Lee cada línea**: algunas deben omitirse si otros programas las usan.

```bash
. ~/lab-fc/entorno.sh
pgrep -x firecracker                              # no debe salir nada
# red
sudo ip link del tap0
sudo nft delete table ip firecracker              # solo si hiciste la salida a Internet
cat ip_forward.antes                              # si era 1, NO ejecutes la línea siguiente
echo 0 | sudo tee /proc/sys/net/ipv4/ip_forward
# solo si añadiste las reglas de Docker
SAL=$(ip -j route list default | jq -r '.[0].dev')
sudo iptables -D DOCKER-USER -i tap0 -o "$SAL" -j ACCEPT
sudo iptables -D DOCKER-USER -i "$SAL" -o tap0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
# jailer
sudo rm -r /srv/jailer/firecracker/lab1
sudo rmdir /sys/fs/cgroup/firecracker/lab1
sudo rm /usr/local/bin/firecracker /usr/local/bin/jailer   # si no los tenías de antes
sudo userdel fclab
# permiso de KVM, según la opción que elegiste
sudo setfacl -x u:"$USER" /dev/kvm                # opción A
sudo gpasswd -d "$USER" kvm                       # opción B, si no estabas antes en el grupo
```

Docker necesita `ip_forward` a 1: si lo pones a 0, sus contenedores pierden la red. Cuando no necesites los ficheros, borra `~/lab-fc` (`raiz` pertenece a root).

## Si algo falla

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `Permission denied` en `/dev/kvm` | Falta el permiso o no has vuelto a entrar | Fase 1 |
| `/dev/kvm` no existe | Virtualización desactivada en el firmware, sin anidar, o VM sin `-cpu host` | Fase 0 |
| La dirección ya está en uso | Queda un *socket* de una ejecución anterior | `rm -f "$SOCK" v.sock` |
| No encuentra el disco o el núcleo | Ruta relativa a otro directorio | Lanza Firecracker desde `~/lab-fc` |
| La API contesta 400 | Orden fuera de sitio o campo mal escrito | Lee `fault_message` en la respuesta |
| El núcleo no monta la raíz | El disco no es `ext4` válido, o falta su soporte en el núcleo | `e2fsck -fn rootfs.ext4` |
| `ping` no responde | La MAC no corresponde a la IP, o `tap0` está caída | `ip -br link show tap0` |
| Hay `ping` pero no Internet | Docker u otro cortafuegos descarta el reenvío | Fase 5, apartado de Docker |
| SSH pide contraseña | La clave no está en el disco | Repite la fase 2 |
| La restauración falla | Cambió una ruta, el disco, la versión o el *hardware* | Debe coincidir todo |
| El jailer falla la segunda vez | La celda conserva ficheros del intento anterior | Bórrala (`/srv/jailer/firecracker/lab1`) y repite la fase 8 |
| El jailer falla al crear el cgroup | Versión de cgroups equivocada | `stat -fc %T /sys/fs/cgroup`: `cgroup2fs` es la 2 |

## Comprueba que lo has entendido

1. ¿Por qué `uname -r` da resultados distintos dentro y fuera?
2. ¿Qué pasaría si quitases la regla `drop` de la fase 5?
3. ¿Por qué se copia el disco al hacer la instantánea?
4. ¿Qué frontera protege al anfitrión si alguien toma el control del proceso Firecracker?

**Respuestas orientativas:** (1) el invitado tiene su propio núcleo; (2) llegaría a la red local, porque Firecracker no filtra; (3) la instantánea solo guarda la memoria y el estado, y el disco debe corresponder a ese momento; (4) seccomp y lo que prepara el jailer: usuario sin privilegios, *chroot* y cgroups.

## Puntos clave

- Firecracker necesita `/dev/kvm`, un núcleo y un disco. No necesita root, salvo para la red y el jailer.
- La API configura primero y arranca después; `--config-file` hace las dos cosas.
- El filtrado de red es responsabilidad del anfitrión.
- vsock y MMDS comunican sin abrir la red.
- Una VM con red de usuario encapsula el laboratorio sin tocar el cortafuegos del equipo.
- La instantánea no incluye el disco y copia los secretos que hubiera en memoria.
- En producción, siempre con el jailer.

## Referencias

- [Primeros pasos](https://github.com/firecracker-microvm/firecracker/blob/main/docs/getting-started.md), [núcleo y disco](https://github.com/firecracker-microvm/firecracker/blob/main/docs/rootfs-and-kernel-setup.md) y [política de núcleos](https://github.com/firecracker-microvm/firecracker/blob/main/docs/kernel-policy.md).
- [Red](https://github.com/firecracker-microvm/firecracker/blob/main/docs/network-setup.md), [vsock](https://github.com/firecracker-microvm/firecracker/blob/main/docs/vsock.md) y [MMDS](https://github.com/firecracker-microvm/firecracker/blob/main/docs/mmds/mmds-user-guide.md).
- [Acciones](https://github.com/firecracker-microvm/firecracker/blob/main/docs/api_requests/actions.md), [métricas](https://github.com/firecracker-microvm/firecracker/blob/main/docs/metrics.md) y [especificación de la API 1.18](https://github.com/firecracker-microvm/firecracker/blob/v1.18.0/src/firecracker/swagger/firecracker.yaml).
- [Instantáneas](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md), [jailer](https://github.com/firecracker-microvm/firecracker/blob/main/docs/jailer.md) y [preparar un anfitrión de producción](https://github.com/firecracker-microvm/firecracker/blob/main/docs/prod-host-setup.md).
- [Red de usuario en QEMU](https://www.qemu.org/docs/master/system/devices/net.html), [virtualización anidada en KVM](https://docs.kernel.org/virt/kvm/x86/running-nested-guests.html), [imágenes de Debian](https://cloud.debian.org/images/cloud/) y [origen NoCloud de cloud-init](https://docs.cloud-init.io/en/latest/reference/datasources/nocloud.html).
- [Docker con iptables](https://docs.docker.com/engine/network/firewall-iptables/).
