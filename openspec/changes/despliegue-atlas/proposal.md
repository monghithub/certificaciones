## Why

La consola vive en titan, un equipo personal que no está siempre encendido, con una base de datos sin copias automáticas. El responsable quiere llevarla a atlas (servidor en la nube, encendido siempre), con despliegue desde la CI, y proteger el avance de los cursos.

El responsable aclara (2026-11-30) que son servicios personales que se levantan bajo demanda: **una caída no es un problema**. Lo que importa es poder reproducir todo desde git y no perder el avance.

## What Changes

- **Imagen publicada** en GHCR desde `main`, con los cursos dentro. La imagen local de titan no cambia.
- **Despliegue automático** en atlas tras una CI en verde, por SSH con una clave que solo ejecuta el script de despliegue. Desactivado hasta definir la variable `DESPLIEGUE_ATLAS`.
- **Vuelta atrás** si la versión nueva no responde, con la base anterior si hubo migración.
- **Copias** cada hora y antes de cada despliegue, comprobadas y con retención. Titan se trae una copia cuando está encendido.
- **Acceso:** Google delante (`auth-admins`) y, además, el usuario de la consola. **Sin acceso libre.**
- **Migración única** del avance: lo de `admin` pasa a `monghit`.
- **Fuera de este cambio:** «Preguntar a Claude» en atlas, más usuarios y una copia en otra nube.

## Capabilities

### New Capabilities
- `despliegue-continuo`: publicar la imagen y desplegarla con comprobación y vuelta atrás.
- `copias-consola`: copias automáticas, comprobadas, con retención, réplica.

### Modified Capabilities
- `deployment`: la imagen publicada incluye los cursos y excluye el material local de terceros.

## Impact

- Repositorio: `Dockerfile`, `.dockerignore`, `.github/workflows/ci.yml`, `ops/atlas/`, `ops/titan/`, pruebas y `docs/consola.md`. Sin migración de base de datos.
- GitHub: entorno `atlas` (solo `main`), sus secretos y el paquete público de la imagen. El contenido ya es público.
- Atlas: aplicación nueva en `/home/deploy/apps/curso`, un script y una clave restringida.
- Titan: la consola se para tras la migración y se conserva como respaldo.
- Requisito: fusionar antes el PR #62 en `main`.
