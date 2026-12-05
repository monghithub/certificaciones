## 1. Servidor

- [x] 1.1 `usuario.email` (migración 0008) y `ACCESO_CABECERA_EMAIL` en la configuración
- [x] 1.2 Entrada por la cabecera en las dependencias, sin cambio de contraseña forzado
- [x] 1.3 Salir suspende la entrada automática; `POST /login/cabecera` la reanuda
- [x] 1.4 Correo en el alta y la edición de usuarios

## 2. Interfaz

- [x] 2.1 Página de acceso con «Entrar como … (correo)» y menú con el origen de la sesión
- [x] 2.2 Campo de correo en la administración

## 3. Pruebas, documentación y despliegue

- [x] 3.1 pytest: entrada, correo desconocido, desactivado, variable sin configurar, salir y volver, correo repetido
- [x] 3.2 `docs/consola.md`, `docs/despliegue.md`, `compose.yaml`, CHANGELOG y journal
- [ ] 3.3 Atlas: variable en `.env` y correo del responsable en su usuario
