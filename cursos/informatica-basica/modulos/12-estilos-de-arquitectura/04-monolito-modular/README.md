# Monolito modular

## Objetivos de aprendizaje

- **4.1** Describir un monolito modular y sus ventajas.
- **4.2** Separar la API pública de un módulo de sus detalles internos.
- **4.3** Verificar la estructura modular con Spring Modulith.

## Qué es

Un **monolito modular** se **despliega como una unidad**, pero está dividido en **módulos por capacidad de negocio** (los contextos delimitados de DDD): Pedidos, Inventario, Pagos. Cada módulo:

- tiene una **API pública** pequeña, que es lo único que ven los demás;
- **oculta** sus detalles internos;
- no forma **ciclos** con otros módulos.

Reúne ventajas de los dos extremos: la sencillez de un despliegue, de las transacciones locales y de las llamadas en memoria, con la modularidad que permite a varios equipos trabajar sin pisarse. Y si un módulo necesita separarse más adelante, sus límites ya están claros. Por eso es el punto de partida recomendado en los temas de DDD y microservicios.

```mermaid
flowchart LR
    subgraph MON["<b>Un solo despliegue</b>"]
        subgraph MP["<b>Pedidos</b>"]
            PA["<b>API pública</b>"]
            PI["<b>Interno</b>"]
        end
        subgraph MI["<b>Inventario</b>"]
            IA["<b>API pública</b>"]
            II["<b>Interno</b>"]
        end
    end
    PI -->|"llamada en memoria"| IA
    IA --> II
    PI -.-x|"prohibido"| II
    class PA,IA componente
    class PI,II capa
    class IA foco
```

```nodos
MON:
  concepto: monolito-modular
MP:
  titulo: Módulo Pedidos
  texto: Un módulo por capacidad de negocio, como un contexto delimitado de DDD.
MI:
  titulo: Módulo Inventario
  texto: Solo expone su API pública. Si algún día se separa como servicio, ese límite ya está claro.
PA:
  titulo: API pública de Pedidos
  texto: Lo único de Pedidos que pueden usar los demás módulos.
PI:
  titulo: Interno de Pedidos
  texto: Su implementación. Llama a otros módulos solo a través de sus APIs públicas.
IA:
  titulo: API pública de Inventario
  texto: La puerta de entrada del módulo. Al ser llamadas en memoria dentro del mismo proceso, sirven las transacciones locales.
II:
  titulo: Interno de Inventario
  texto: Oculto. Herramientas como Spring Modulith o import-linter hacen fallar la compilación o las pruebas si otro módulo lo usa.
  seccion: 12-estilos-de-arquitectura/04-monolito-modular#spring-modulith
```

El riesgo: sin comprobaciones, los módulos se van usando por dentro hasta que el monolito modular vuelve a ser un monolito enredado.

## Spring Modulith

**Spring Modulith** trata cada paquete directo bajo el de la aplicación como un módulo, y verifica sus reglas. Probado con **Spring Modulith 2.1.2** y Spring Boot 4.1.2:

```text
tienda
├── TiendaApplication.java
├── inventario
│   ├── Inventario.java            ← API pública del módulo
│   └── interno
│       └── Almacen.java           ← detalle interno
└── pedidos
    └── Pedidos.java
```

Basta una prueba:

```java
@Test
void estructuraModular() {
    ApplicationModules modulos = ApplicationModules.of(TiendaApplication.class);
    modulos.verify();
}
```

Si `Pedidos` usa directamente `Almacen`, del interior de inventario:

```text
MODULO inventario -> paquete tienda.inventario
MODULO pedidos -> paquete tienda.pedidos
org.springframework.modulith.core.Violations:
- Module 'pedidos' depends on non-exposed type tienda.inventario.interno.Almacen within module 'inventario'!
Method <tienda.pedidos.Pedidos.crear(java.lang.String, int)> calls method
<tienda.inventario.interno.Almacen.unidades(java.lang.String)> in (Pedidos.java:6)
```

Cambiado para usar la API pública (`Inventario.hayStock`), la prueba **pasa**. Y si después `Inventario` importa `Pedidos`:

```text
- Cycle detected: Slice inventario ->
                Slice pedidos ->
                Slice inventario
```

Las dos erosiones típicas, usar el interior de otro módulo y crear ciclos, se detectan en la CI. Spring Modulith ofrece además eventos entre módulos con publicación fiable y documentación generada de la estructura. En otros entornos, ArchUnit (Java) o import-linter (Python) comprueban reglas equivalentes.

## Puntos clave

- Monolito modular: un despliegue, módulos por capacidad de negocio con API pública e interior oculto.
- Une la sencillez del monolito con la modularidad; es un buen punto de partida.
- Sin comprobaciones, los límites se erosionan.
- Spring Modulith detectó el uso de un tipo interno de otro módulo y un ciclo entre módulos.

## Referencias

- Spring Modulith, [Fundamentals](https://docs.spring.io/spring-modulith/reference/fundamentals.html).
- Spring Modulith, [Verifying application module structure](https://docs.spring.io/spring-modulith/reference/verification.html).
- Martin Fowler, [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html).
