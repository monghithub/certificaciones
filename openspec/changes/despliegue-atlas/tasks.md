## 1. Imagen

- [ ] 1.1 Etapa `publicada` con los cursos; `.dockerignore` excluye `libros.yaml`
- [ ] 1.2 Prueba: la imagen publicada no contiene `libros.yaml`, bases ni `.env`

## 2. Copias

- [ ] 2.1 `ops/atlas/copia.py`: copia en línea, comprobación y retención
- [ ] 2.2 `ops/atlas/restaurar.sh`, con copia de lo actual antes de restaurar
- [ ] 2.3 `ops/titan/`: temporizador de usuario que trae y comprueba las copias
- [ ] 2.4 Pruebas: base vacía, base dañada, retención y restauración

## 3. Despliegue

- [ ] 3.1 `ops/atlas/compose.yaml` y `env.example` sin datos privados
- [ ] 3.2 `ops/atlas/desplegar.sh`: bloqueo, copia, arranque, comprobación y vuelta atrás
- [ ] 3.3 Jobs `publicar` y `desplegar` en `ci.yml`, solo en `main` y con `DESPLIEGUE_ATLAS`
- [ ] 3.4 Pruebas: argumento no válido, versión que no arranca, acceso libre definido

## 4. Migración

- [ ] 4.1 `scripts/pasar_avance.py` sobre una copia, con recuentos y pruebas

## 5. Puesta en marcha (con autorización expresa)

- [ ] 5.1 Clave restringida, entorno `atlas` y secretos en GitHub
- [ ] 5.2 Instalación con base de prueba y simulacro de restauración
- [ ] 5.3 Migración del avance y parada de titan
- [ ] 5.4 Activar el despliegue automático

## 6. Cierre

- [ ] 6.1 `docs/consola.md`, CHANGELOG, journal e inventario de atlas
- [ ] 6.2 PR, CI y revisión
