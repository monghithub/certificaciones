# Portales y caminos recomendados

## Objetivos de aprendizaje

- **3.1** Distinguir plataforma de portal.
- **3.2** Explicar qué es un camino recomendado (*golden path*).
- **3.3** Describir Backstage y sus piezas.
- **3.4** Escribir una ficha del catálogo.

## Plataforma y portal

El **portal** es la puerta de entrada; la **plataforma** es lo que hay detrás. Un portal sin automatización es una página de enlaces.

## Caminos recomendados

Un **camino recomendado** (*golden path*) es la forma documentada y apoyada de hacer algo habitual: por ejemplo, crear un servicio nuevo con su repositorio, su integración continua y su observabilidad. No es obligatorio, pero es el más cómodo.

## Backstage

[Backstage](https://backstage.io/) es un marco abierto para construir portales de desarrollo. Lo creó Spotify, tiene licencia Apache 2.0 y es un proyecto de la CNCF en **incubación**.

| Pieza | Para qué |
|---|---|
| Catálogo de software | Saber qué existe y de quién es |
| Plantillas | Crear proyectos desde un camino recomendado |
| TechDocs | Documentación en Markdown junto al código |
| Complementos | Integrar otras herramientas |

```mermaid
flowchart LR
    D["<b>Desarrollador</b>"]
    T["<b>Plantilla</b>"]
    R["<b>Repositorio</b><br/>con catalog-info.yaml"]
    C["<b>Catálogo</b>"]
    X["<b>TechDocs</b>"]
    D --> T
    T --> R
    R --> C
    R --> X
    class D actor
    class T accion
    class R dato
    class C,X componente
    class T foco
```

```nodos
D:
  titulo: Desarrollador
  texto: Rellena un formulario en el portal.
T:
  concepto: camino-recomendado
R:
  titulo: Repositorio
  texto: Se crea con la estructura, la integración continua y la ficha del catálogo.
C:
  concepto: catalogo-de-software
X:
  titulo: TechDocs
  texto: Publica la documentación escrita en Markdown junto al código.
```

## Una ficha del catálogo

Cada componente se describe con un `catalog-info.yaml` en su repositorio:

```yaml
apiVersion: backstage.io/v1alpha1
kind: Component
metadata:
  name: api-pagos
  description: API de cobros
spec:
  type: service
  lifecycle: production
  owner: equipo-pagos
  system: tienda
```

El catálogo admite otros tipos, como `API`, `Resource`, `System`, `Domain`, `Group` o `User`.

**Cuándo usar Backstage**: hay muchos servicios y equipo para mantenerlo. Es un marco que se **construye**, no un producto que se instala sin más. **Cuándo no**: con pocos servicios basta una página con enlaces y buenas plantillas de repositorio.

## Puntos clave

- El portal es la entrada; la plataforma, lo que hay detrás.
- Un camino recomendado es cómodo y apoyado, no obligatorio.
- Backstage: catálogo, plantillas, TechDocs y complementos.
- Cada componente se describe con `catalog-info.yaml`.

## Referencias

- Backstage, [inicio](https://backstage.io/docs/getting-started/), [formato del catálogo](https://backstage.io/docs/features/software-catalog/descriptor-format), [plantillas](https://backstage.io/docs/features/software-templates/) y [TechDocs](https://backstage.io/docs/features/techdocs/).
- [Repositorio de Backstage](https://github.com/backstage/backstage).

## Práctica: Backstage en un contenedor

**Objetivo:** crear un portal con Backstage, añadir un componente al catálogo y empaquetarlo en una imagen.

> Los comandos parten de la documentación oficial (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si algo ha cambiado, forma parte de la práctica.

La documentación pide Node.js 24 o 26, Yarn 4.4.1, 6 GB de memoria y 20 GB de disco.

### 1. Crear la aplicación dentro de un contenedor

```bash
mkdir -p lab-backstage && cd lab-backstage
docker run --rm -it -p 127.0.0.1:3000:3000 -p 127.0.0.1:7007:7007 \
  -v "$PWD":/lab -w /lab node:24-trixie bash
```

Dentro del contenedor:

```bash
apt-get update && apt-get install -y build-essential python3
corepack enable
npx @backstage/create-app@latest      # nombre: portal
cd portal && yarn start
```

Abre `http://localhost:3000`. Si no responde desde fuera del contenedor, ajusta la dirección de escucha en `app-config.yaml`.

### 2. Añadir un componente

Crea un `catalog-info.yaml` como el de la lección y regístralo en `app-config.yaml`, en `catalog.locations`, como un fichero local.

### 3. Empaquetar

```bash
yarn install --immutable
yarn tsc
yarn build:backend
docker image build . -f packages/backend/Dockerfile --tag backstage
docker run -it -p 127.0.0.1:7007:7007 backstage
```

Construye la imagen desde tu equipo, no desde el contenedor. La documentación avisa de que el acceso de invitado no está pensado para contenedores: configura un proveedor de identidad antes de publicarlo.

### 4. Qué observar

1. ¿Quién aparece como responsable de tu componente?
2. ¿Qué tendrías que añadir para que crear un servicio sea un formulario?

**Solución orientativa:** el responsable sale de `spec.owner`. Para crear servicios hace falta una plantilla con pasos como `fetch:template`, `publish:github` y `catalog:register`.
