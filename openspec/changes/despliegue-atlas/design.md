## Context

`ci.yml` comprueba y construye la imagen, pero no publica ni despliega. La imagen no lleva los cursos: se montan desde `./cursos`. Los datos están en SQLite (modo WAL), en un volumen. Atlas ya tiene Traefik con Let's Encrypt, acceso con Google y la red `proxy`.

El repositorio es **público**: ni direcciones, ni dominios, ni correos, ni claves se versionan. Van en secretos del entorno o en el `.env` del servidor.

## Goals / Non-Goals

**Goals:** desplegar sin intervención y sin perder el avance; poder volver atrás; poder restaurar.

**Non-Goals:** alta disponibilidad ni avisos; PostgreSQL; dos consolas con datos sincronizados; «Preguntar a Claude» en atlas (su trabajador está en titan).

## Decisions

| Decisión | Alternativa descartada | Por qué |
|---|---|---|
| Cursos dentro de una etapa `publicada` de la imagen | `git pull` en el servidor | Código y contenido cambian juntos y se vuelve atrás juntos |
| Desplegar por **resumen** (`sha256:…`) | Etiqueta `latest` | Se sabe qué se ejecuta y a qué se vuelve |
| Job en `ci.yml` con `needs` de los demás | Workflow aparte | No se despliega nada sin todas las comprobaciones |
| Clave con `restrict` y orden forzada, que solo acepta un resumen válido | Clave normal de `deploy` | `deploy` está en el grupo `docker`, que equivale a root |
| El script de atlas se instala a mano desde `ops/` | Que la CI lo actualice | Quien comprometa la CI no puede cambiar lo que se ejecuta como `deploy` |
| Copia en línea de SQLite, con `integrity_check`, una al día | Copias cada hora, o Litestream | Lo pidió el responsable (2026-12-01): un día de pérdida máxima es aceptable en un servicio personal |
| Titan **tira** de las copias | Que atlas las envíe | Si atlas se ve comprometido, no puede borrar las de titan |
| Cron cada hora que solo copia si no hay copia de hoy | Una hora fija | Atlas puede estar apagado a esa hora |
| Retención: 30 diarias y 12 mensuales, contando copias y no tiempo; titan no borra | Una sola copia que se sobrescribe | Una copia vacía no puede pisar la última buena, y si dejan de hacerse no se borra nada |
| Imagen por `compose.imagen.yaml` sobre la instalación de la guía | `ops/atlas/compose.yaml` aparte | Un solo juego de ficheros de Compose para todas las instalaciones |
| Comprobar contenido, no solo que el fichero exista | Fiarse del código de salida | Una copia vacía puede «terminar bien» |

### Copia válida

Pasa `integrity_check`, tiene la tabla `alembic_version` y al menos un usuario. Se escribe con nombre temporal y se renombra solo si es válida. La limpieza nunca borra la copia válida más reciente.

### Despliegue

1. Bloqueo, para que no haya dos a la vez.
2. Copia previa. Sin copia válida no se despliega.
3. Descargar la imagen y arrancarla.
4. Esperar a que esté sana. Si no, volver al resumen anterior; si la versión de `alembic_version` cambió, restaurar la copia previa.
5. Borrar solo imágenes antiguas de esta aplicación (se conservan tres).

### Migración del avance

Se ejecuta sobre una **copia**: pasa a `monghit` las lecturas, los intentos y las matrículas de `admin`, y las dudas. Si un registro existe en los dos, se conserva el más antiguo. Se comparan los recuentos antes y después, y la base de titan no se modifica. `monghit` es hoy `estudiante`: se decide en la revisión si pasa a `admin`.

## Risks / Trade-offs

- [La consola sale a Internet] → Google delante, `COOKIE_SECURE=true`, sin `ACCESO_LIBRE_USUARIO` (el script se niega a desplegar si está definido) y sin puertos publicados. El mínimo de contraseña sube a 10; las contraseñas actuales siguen valiendo.
- [El bloqueo de intentos usa la IP] → `FORWARDED_ALLOW_IPS` con la red `proxy`; otro contenedor de esa red podría falsearla.
- [Versión con migración defectuosa] → copia previa y restauración. Se pierde lo escrito en esos segundos.
- [Atlas y titan se pierden a la vez] → no cubierto; una copia cifrada en otra nube queda para otro cambio.
- [Titan apagado muchos días] → no hay réplica reciente.
- [Atlas apagado] → no hay copia ese día; tampoco hay cambios que copiar.

## Migration Plan

1. Fusionar #62 y revisar esta propuesta.
2. Instalar en atlas con una base **de prueba**; comprobar acceso, copia, restauración y vuelta atrás.
3. Parar la consola de titan, copiar, migrar la copia, subirla y comprobar los recuentos.
4. Activar `DESPLIEGUE_ATLAS`. Titan queda parado como respaldo.

**Vuelta atrás:** traer la última copia de atlas a titan y arrancar allí.

## Open Questions

Ninguna. El responsable aprobó la propuesta y que `monghit` pase a `admin` (2026-12-01).
