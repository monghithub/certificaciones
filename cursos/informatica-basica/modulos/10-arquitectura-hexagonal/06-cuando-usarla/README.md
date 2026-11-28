# Cuándo usarla y con qué se compara

## Objetivos de aprendizaje

- **6.1** Comparar la arquitectura hexagonal con la arquitectura en capas.
- **6.2** Relacionar hexagonal con la arquitectura cebolla y con Clean Architecture.
- **6.3** Decidir cuándo compensa y cuándo no.
- **6.4** Distinguir hexagonal de microservicios y de DDD.

## Hexagonal frente a capas

La **arquitectura en capas** clásica apila presentación, negocio y datos. Cada capa usa la de debajo, así que el negocio **depende** de la capa de datos. Martin Fowler señala que lo valioso de esa separación es distinguir presentación, dominio y datos; hexagonal conserva esa separación, pero cambia la dirección de las dependencias.

| | En capas (clásica) | Hexagonal |
|---|---|---|
| Forma | Pila vertical: arriba la interfaz, abajo los datos | Un dentro (aplicación) y un fuera simétrico |
| Dependencia del negocio | Hacia la capa de datos | Hacia nada: la infraestructura depende de la aplicación |
| Quién define la interfaz de persistencia | La capa de datos | La aplicación (puerto de salida) |
| Probar el negocio sin base de datos | Difícil: hay que sustituir clases de la capa inferior | Natural: se pasa un doble del puerto |
| Interfaz y base de datos | Conceptos distintos (arriba y abajo) | Ambas son «el exterior», con puertos y adaptadores |

Una arquitectura en capas en la que el negocio define interfaces y la capa de datos las implementa ya se parece mucho a hexagonal: la diferencia esencial es **la inversión de dependencias**.

## Cebolla y Clean Architecture

Tras hexagonal (2005) aparecieron otras propuestas con la misma idea central: **el negocio en el centro y las dependencias apuntando hacia dentro**.

- **Arquitectura cebolla** (*Onion Architecture*, Jeffrey Palermo, 2008): anillos concéntricos con el modelo de dominio en el centro, servicios de dominio y de aplicación alrededor, y la infraestructura y la interfaz en el anillo exterior.
- **Clean Architecture** (Robert C. Martin, 2012): sintetiza hexagonal, cebolla y otras en círculos concéntricos (entidades, casos de uso, adaptadores de interfaz, frameworks y controladores) y formula la **regla de dependencias**: el código fuente solo puede depender hacia dentro.

```mermaid
flowchart LR
    H["<b>Hexagonal</b><br/>Cockburn, 2005"]
    O["<b>Cebolla</b><br/>Palermo, 2008"]
    C["<b>Clean Architecture</b><br/>Martin, 2012"]
    R["<b>Regla común</b><br/>dependencias hacia dentro"]
    H --> R
    O --> R
    C --> R
    class H,O,C idea
    class R decision
    class R foco
```

```nodos
H:
  concepto: arquitectura-hexagonal
O:
  concepto: arquitectura-cebolla
C:
  concepto: clean-architecture
R:
  concepto: regla-de-dependencias
```

En la práctica, las tres llevan a un código muy parecido. Hexagonal pone el acento en los **puertos y la simetría** entre entradas y salidas; cebolla y Clean Architecture, en los **anillos** de dentro del núcleo (entidades frente a casos de uso). Muchos equipos usan los nombres casi como sinónimos.

## Cuándo compensa

Hexagonal tiene un coste: más tipos (puertos, modelos por adaptador), conversiones entre ellos y una estructura que hay que explicar al equipo. Compensa cuando ese coste se recupera:

| Situación | ¿Hexagonal? | Por qué |
|---|---|---|
| Reglas de negocio con peso (reservas, precios, permisos) que vivirán años | Sí | Las reglas se protegen y se prueban rápido |
| Varias entradas para las mismas operaciones (API, cola, tareas programadas) | Sí | Un adaptador por entrada, un solo caso de uso |
| Proveedores o infraestructura que pueden cambiar | Sí | El cambio se queda en un adaptador |
| CRUD fino: guardar y leer formularios sin reglas | Normalmente no | Las conversiones no aportan; basta una arquitectura simple |
| Script de un solo uso o prototipo que se va a tirar | No | El coste no se recupera |
| Servicio que solo transforma datos entre dos sistemas | Depende | Si no hay reglas propias, el «dominio» queda vacío |

Se puede aplicar **de forma gradual**: empezar con la regla de dependencias y puertos solo donde hay infraestructura que aislar, y añadir piezas cuando hagan falta.

## Qué no es hexagonal

- **No es microservicios.** Es una forma de organizar el código de **una** aplicación. Un monolito puede ser hexagonal, y un microservicio puede no serlo.
- **No es DDD.** *Domain-Driven Design* trata de modelar el negocio (lenguaje ubicuo, contextos delimitados, agregados). Hexagonal trata de aislar ese modelo de la tecnología. Se combinan muy bien, porque hexagonal deja al modelo de DDD un sitio limpio donde vivir, pero son independientes.
- **No impone carpetas.** Los nombres `dominio`, `aplicacion` e `infraestructura` son una convención. Lo que define la arquitectura son las dependencias, no los nombres de los paquetes.

## Puntos clave

- Frente a la arquitectura en capas, hexagonal invierte la dependencia entre el negocio y la persistencia, y trata la interfaz y la base de datos como «exterior» por igual.
- Cebolla (2008) y Clean Architecture (2012) comparten con hexagonal (2005) la regla de que las dependencias apuntan hacia dentro.
- Compensa con reglas de negocio con peso, varias entradas o infraestructura que puede cambiar.
- No compensa en un CRUD fino, un script o un prototipo desechable.
- Se puede adoptar de forma gradual.
- No es microservicios ni DDD, aunque combina bien con ambos.

## Referencias

- Martin Fowler, [Presentation Domain Data Layering](https://martinfowler.com/bliki/PresentationDomainDataLayering.html).
- Jeffrey Palermo, [The Onion Architecture, part 1](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/).
- Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html).
- Martin Fowler, [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html) (un concepto de DDD).
