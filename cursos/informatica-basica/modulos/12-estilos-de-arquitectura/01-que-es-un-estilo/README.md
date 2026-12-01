# Qué es un estilo de arquitectura

## Objetivos de aprendizaje

- **1.1** Definir un estilo de arquitectura por sus reglas de dependencia.
- **1.2** Relacionar los estilos con los atributos de calidad que favorecen.
- **1.3** Distinguir la estructura del código de la forma de desplegarlo.

## Reglas sobre dependencias

Un **estilo de arquitectura** es un conjunto de reglas sobre cómo se reparten las responsabilidades y, sobre todo, **en qué dirección pueden ir las dependencias**. Las preguntas que responde cada estilo:

- ¿Qué parte del sistema es la más importante y debe estar más protegida?
- ¿Quién puede conocer a quién?
- ¿Qué cambia junto y qué debe poder cambiar por separado?

Las diferencias entre estilos (capas, hexagonal, cebolla, limpia) son menores de lo que sugieren sus diagramas; lo esencial es **adónde apuntan las flechas**.

## Atributos de calidad

Ningún estilo es mejor en todo. Cada uno favorece unos **atributos de calidad** a costa de otros. La norma ISO/IEC 25010 define nueve características de calidad del producto, entre ellas la adecuación funcional, la eficiencia de desempeño, la compatibilidad, la capacidad de interacción y la mantenibilidad. Para los estilos de este tema, la que más pesa es la **mantenibilidad**: lo fácil que es entender, probar y cambiar el sistema.

| Estilo | Favorece | A cambio de |
|---|---|---|
| Capas | Sencillez, familiaridad | El negocio depende de la persistencia |
| Hexagonal, cebolla, limpia | Probar y cambiar el dominio sin la tecnología | Más interfaces y traducciones |
| Monolito modular | Modularidad con un solo despliegue | Escalar y desplegar todo junto |
| Microservicios | Despliegue y escala independientes por equipo | Red, consistencia eventual, operación |
| Dirigida por eventos | Desacoplamiento en el tiempo | Flujos difíciles de seguir, consistencia eventual |

Elegir un estilo es elegir **qué compromisos aceptar**, según lo que importa en el sistema concreto.

## Estructura y despliegue

Conviene separar dos ejes que se mezclan a menudo:

- **Estructura interna**: cómo se organiza el código y adónde apuntan las dependencias (capas, hexagonal, limpia).
- **Despliegue**: en cuántas unidades se ejecuta (monolito, monolito modular, microservicios).

Son independientes. Un microservicio puede ser hexagonal por dentro, y un monolito modular puede tener cada módulo en capas. Los temas de arquitectura hexagonal, DDD, microservicios y arquitectura dirigida por eventos tratan cada pieza a fondo; este tema las compara.

## Puntos clave

- Un estilo es, sobre todo, un conjunto de reglas sobre la dirección de las dependencias.
- Cada estilo favorece unos atributos de calidad a costa de otros: elegir es aceptar compromisos.
- Estructura interna y despliegue son ejes distintos y combinables.

## Referencias

- Martin Fowler, [Software Architecture Guide](https://martinfowler.com/architecture/).
- ISO 25000, [ISO/IEC 25010](https://iso25000.com/en/iso-25000-standards/iso-25010).
