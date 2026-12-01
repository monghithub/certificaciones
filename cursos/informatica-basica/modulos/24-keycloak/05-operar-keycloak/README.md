# Operar Keycloak

## Objetivos de aprendizaje

- **5.1** Distinguir el modo de desarrollo del de producción.
- **5.2** Configurar la base de datos, el nombre de host y el proxy.
- **5.3** Versionar la configuración con exportación e importación de realms o con la API de administración.
- **5.4** Aplicar las prácticas de seguridad básicas al operar Keycloak.

## Desarrollo frente a producción

| | `start-dev` | `start` |
|---|---|---|
| HTTP | Habilitado | Deshabilitado por defecto: exige HTTPS o un proxy que termine TLS |
| Nombre de host | Resolución no estricta | Hay que configurarlo (`--hostname`) |
| Base de datos | `dev-file`, solo para pruebas | Una base de datos real (PostgreSQL, MySQL, MariaDB, Oracle, SQL Server) |
| Caché | Local | Distribuida, para varios nodos |

La documentación de Keycloak es clara: la base de datos `dev-file` **no es adecuada para producción** y debe sustituirse antes de desplegar.

## Configuración típica de producción

```bash
bin/kc.sh start \
  --db=postgres --db-url=jdbc:postgresql://bd:5432/keycloak \
  --db-username=keycloak --db-password=… \
  --hostname=https://login.example.com \
  --http-enabled=true --proxy-headers=xforwarded
```

- **Base de datos:** todo el estado (realms, usuarios, sesiones persistentes) vive ahí; haz copias de seguridad como de cualquier base de datos crítica.
- **Nombre de host:** debe ser la URL pública, porque forma parte del emisor (`iss`) de los tokens. Si cambia, las API dejarán de aceptar los tokens.
- **Proxy inverso:** si Keycloak está detrás de un proxy (Traefik, NGINX) que termina TLS, se le indica que confíe en sus cabeceras con `--proxy-headers`, y el tráfico entre el proxy y Keycloak puede ir por HTTP dentro de una red privada.
- **Configuración por variables:** cada opción tiene su variable de entorno (`KC_DB`, `KC_HOSTNAME`…), cómodo en contenedores.

## La configuración como código

Configurar a mano en la consola no es repetible. Dos formas de versionar la configuración:

- **Exportar e importar realms:** `kc.sh export --realm tienda --file tienda.json` genera un JSON con la configuración del realm. Al arrancar con `--import-realm`, Keycloak importa los ficheros `.json` de su directorio `data/import`. Útil para entornos de prueba reproducibles.
- **API de administración:** todo lo que hace la consola se puede hacer con la API REST (es lo que se usó en este tema para crear realm, clientes, roles, grupos y mapeadores) o con herramientas que la usan, como proveedores de Terraform.

Ojo: una exportación puede incluir **secretos de clientes** y, según las opciones, **usuarios con sus credenciales**. Trátala como información sensible.

## Prácticas de seguridad

- No uses el realm `master` para las aplicaciones y protege su consola: idealmente, accesible solo desde la red de administración.
- Crea administradores con nombre propio y retira la cuenta inicial (`KC_BOOTSTRAP_ADMIN_*` es solo para el arranque).
- Mantén Keycloak **actualizado**: es una pieza crítica de seguridad y publica correcciones con frecuencia.
- Revisa los clientes: sin flujos innecesarios, con URI de redirección exactas y secretos rotados.
- Vigila los registros y los eventos de inicio de sesión (Keycloak puede guardar eventos de usuario y de administración).

## Puntos clave

- `start-dev` es solo para pruebas; producción usa `start`, HTTPS o un proxy, un nombre de host y una base de datos real.
- La base de datos `dev-file` no es apta para producción.
- El nombre de host forma parte del emisor de los tokens: no lo cambies a la ligera.
- Versiona la configuración con exportación e importación o con la API de administración; las exportaciones pueden llevar secretos.
- Protege el realm master, retira el administrador inicial y mantén Keycloak actualizado.

## Referencias

- Keycloak, [Configuring Keycloak](https://www.keycloak.org/server/configuration).
- Keycloak, [Configuring Keycloak for production](https://www.keycloak.org/server/configuration-production).
- Keycloak, [Configuring the database](https://www.keycloak.org/server/db) y [Configuring the hostname](https://www.keycloak.org/server/hostname).
- Keycloak, [Importing and exporting realms](https://www.keycloak.org/server/importExport).
