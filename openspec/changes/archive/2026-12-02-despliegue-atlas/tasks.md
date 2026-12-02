## 1. Imagen

- [x] 1.1 Etapa `publicada` con los cursos; `.dockerignore` excluye `libros.yaml`
- [x] 1.2 Prueba: la imagen publicada no contiene `libros.yaml`, bases ni `.env`

## 2. Copias

- [x] 2.1 `ops/atlas/copia-diaria.sh` y `ops/podar.py`: copia diaria comprobada y retención
- [x] 2.2 Restauración con copia de lo actual: `scripts/copia_consola.sh restaurar` (ya existía)
- [x] 2.3 `ops/titan/`: temporizador de usuario que trae y comprueba las copias
- [x] 2.4 Pruebas: base vacía, una al día, retención, réplica y servidor apagado

## 3. Despliegue

- [x] 3.1 `compose.imagen.yaml` sobre la instalación de la guía, sin datos privados
- [x] 3.2 `ops/atlas/desplegar.sh`: bloqueo, copia, arranque, comprobación y vuelta atrás
- [x] 3.3 Jobs `publicar` y `desplegar` en `ci.yml`, solo en `main` y con `DESPLIEGUE_ATLAS`
- [x] 3.4 Pruebas: argumento no válido, versión que no arranca, acceso libre definido

## 4. Migración

- [x] 4.1 `scripts/pasar_avance.py` sobre una copia, con recuentos y pruebas

## 5. Puesta en marcha (con autorización expresa)

- [x] 5.1 Clave restringida, entorno `atlas` y secretos en GitHub
- [x] 5.2 Instalación y simulacro de restauración (2026-12-01, con la copia real)
- [x] 5.3 Migración del avance y parada de titan (2026-12-01)
- [x] 5.4 Activar el despliegue automático

## 6. Cierre

- [x] 6.1 `docs/despliegue.md`, CHANGELOG, journal
- [x] 6.2 PR, CI y revisión
