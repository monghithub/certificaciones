## 1. Consola

- [x] 1.1 `/admin/dudas`: listado de todas las conversaciones con filtros por curso, usuario y estado
- [x] 1.2 `/admin/dudas/{id}`: detalle de solo lectura
- [x] 1.3 Borrado con confirmación y CSRF; la respuesta que llegue de una duda borrada se descarta
- [x] 1.4 Tabla de olvidos (migración) y API interna para entregarlos y confirmarlos
- [x] 1.5 Enlace «Dudas» en el menú de administración

## 2. Trabajador

- [x] 2.1 La caché guarda el id de la conversación y el de la sesión
- [x] 2.2 Al recibir olvidos quita sus entradas de la caché (las antiguas por curso, pregunta y texto) y el fichero de sesión
- [x] 2.3 Pruebas

## 3. Cierre

- [x] 3.1 `docs/consola.md`, CHANGELOG y journal
- [ ] 3.2 PR, CI, despliegue, prueba en atlas y archivo del cambio
