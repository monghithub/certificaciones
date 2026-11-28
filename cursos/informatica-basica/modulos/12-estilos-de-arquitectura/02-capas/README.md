# Capas

## Objetivos de aprendizaje

- **2.1** Describir la arquitectura en capas y su regla de dependencia.
- **2.2** Reconocer sus problemas habituales.
- **2.3** Comprobar automáticamente las reglas entre capas.

## Presentación, dominio y datos

La forma más extendida de organizar una aplicación: capas horizontales, como describe Fowler en *PresentationDomainDataLayering*:

- **Presentación**: atiende HTTP y muestra resultados.
- **Lógica de negocio** (dominio): validaciones y cálculos.
- **Acceso a datos**: la base de datos y los servicios remotos.

La regla: cada capa solo depende de las de **debajo**. La presentación llama al negocio, el negocio al acceso a datos, nunca al revés. Es sencilla, conocida por todos y suficiente para muchas aplicaciones.

## Problemas habituales

- **El negocio depende de la base de datos**: como el acceso a datos está debajo, las reglas de negocio importan clases de persistencia (entidades JPA, sesiones). Probar el negocio exige la base de datos, y cambiar de tecnología toca el núcleo. Es el problema que resuelven hexagonal, cebolla y limpia invirtiendo esa dependencia (lección 3).
- **Capas que solo pasan datos**: peticiones que atraviesan la capa de negocio sin que esta haga nada, solo para llegar a los datos. Si casi todo es así, quizá la aplicación sea un CRUD y no necesite más.
- **Saltarse capas o ir hacia arriba**: un repositorio que llama a un controlador, o un servicio que conoce la web. Pasa poco a poco, sin que nadie lo decida.

## Comprobar las reglas

Las reglas que no se comprueban se erosionan. **import-linter** comprueba contratos sobre las importaciones en Python:

```ini
[importlinter:contract:capas]
name = Capas: web -> aplicacion -> dominio
type = layers
layers =
    web
    aplicacion
    dominio
containers = tienda

[importlinter:contract:dominio-puro]
name = El dominio no depende de la infraestructura
type = forbidden
source_modules = tienda.dominio
forbidden_modules = tienda.infraestructura
```

Con el código correcto:

```text
Capas: web -> aplicacion -> dominio KEPT
El dominio no depende de la infraestructura KEPT
Contracts: 2 kept, 0 broken.
```

Después se introdujeron dos atajos: el dominio guarda directamente con el repositorio SQL y la aplicación importa la web:

```text
tienda.aplicacion is not allowed to import tienda.web:
- tienda.aplicacion.crear_pedido -> tienda.web.api (l.3)

tienda.dominio is not allowed to import tienda.infraestructura:
-   tienda.dominio.pedido -> tienda.infraestructura.repo_sql (l.1)

Contracts: 0 kept, 2 broken.
```

Cada violación con su fichero y su línea. Ejecutado en la CI, el atajo no llega a la rama principal. En Java, **ArchUnit** hace lo mismo con pruebas de JUnit. Son **funciones de aptitud**: comprobaciones automáticas de una característica de la arquitectura.

## Puntos clave

- Capas: presentación, negocio y datos; cada una depende solo de las de debajo.
- Su problema principal: el negocio depende de la persistencia.
- Las capas que solo pasan datos indican que quizá basta un CRUD.
- import-linter (Python) y ArchUnit (Java) convierten las reglas en pruebas: las dos violaciones se detectaron con fichero y línea.

## Referencias

- Martin Fowler, [Presentation Domain Data Layering](https://martinfowler.com/bliki/PresentationDomainDataLayering.html).
- [import-linter](https://import-linter.readthedocs.io/en/stable/) y sus [tipos de contrato](https://import-linter.readthedocs.io/en/stable/contract_types/).
- [ArchUnit User Guide](https://www.archunit.org/userguide/html/000_Index.html).
- Thoughtworks, [Architectural fitness function](https://www.thoughtworks.com/radar/techniques/architectural-fitness-function).
