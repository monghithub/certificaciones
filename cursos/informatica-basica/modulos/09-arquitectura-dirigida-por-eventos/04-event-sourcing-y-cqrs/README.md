# Event sourcing y CQRS

## Objetivos de aprendizaje

- **4.1** Reconstruir el estado a partir de eventos.
- **4.2** Conocer las ventajas y los costes del event sourcing.
- **4.3** Explicar CQRS y las proyecciones.
- **4.4** Decidir cuándo no usar estos patrones.

## Event sourcing

Normalmente se guarda el **estado actual** (el saldo de una cuenta). Con **event sourcing** se guardan los **hechos** que llevaron a él, y el estado se **calcula**:

```python
eventos = [("CuentaAbierta", {"titular": "ana"}),
           ("Ingreso", {"importe": 100}),
           ("Retirada", {"importe": 30}),
           ("Ingreso", {"importe": 50})]

def aplicar(estado, evento):
    tipo, datos = evento
    if tipo == "CuentaAbierta":
        return {"titular": datos["titular"], "saldo": 0, "movimientos": 0}
    if tipo == "Ingreso":
        return {**estado, "saldo": estado["saldo"] + datos["importe"], "movimientos": estado["movimientos"] + 1}
    if tipo == "Retirada":
        return {**estado, "saldo": estado["saldo"] - datos["importe"], "movimientos": estado["movimientos"] + 1}

reduce(aplicar, eventos, None)       # {'titular': 'ana', 'saldo': 120, 'movimientos': 3}
reduce(aplicar, eventos[:3], None)   # {'titular': 'ana', 'saldo': 70, 'movimientos': 2}
```

Fowler lo describe así: cada cambio de estado se registra como un evento y el estado se puede reconstruir en cualquier momento reprocesándolos; el **almacén de eventos** es la fuente de verdad. La segunda línea muestra una ventaja: el estado **en cualquier punto del pasado** se obtiene aplicando solo los eventos hasta ese momento.

| Ventajas | Costes |
|---|---|
| Historial completo y auditable, sin perder nada | Consultar el estado actual exige reconstruirlo o mantener proyecciones |
| Reconstruir el estado de cualquier fecha | Los eventos son para siempre: cambiar su formato exige versionarlos |
| Nuevas vistas a partir de eventos antiguos | Más difícil de entender y de operar que un CRUD |
| Encaja con la publicación de eventos | Con muchos eventos por entidad, hacen falta instantáneas (*snapshots*) |

## CQRS

**CQRS** (*Command Query Responsibility Segregation*) usa **un modelo para escribir y otro para leer**. Fowler lo atribuye a Greg Young. El lado de escritura valida y aplica las reglas; el de lectura tiene **proyecciones** con la forma justa para cada consulta (una tabla desnormalizada para el listado de pedidos, un índice de búsqueda para el catálogo).

Con event sourcing, las proyecciones se construyen consumiendo los eventos. Y como se alimentan de forma asíncrona, **las lecturas pueden ir un poco por detrás** de las escrituras: el usuario guarda un cambio y, durante un instante, el listado aún no lo muestra. Hay que diseñar la interfaz para eso.

```mermaid
flowchart LR
    U["<b>Usuario</b>"]
    subgraph ESC["<b>Escritura</b>"]
        CMD["<b>Comando</b><br/>valida las reglas"]
        ES[("<b>Almacén de eventos</b><br/>fuente de verdad")]
    end
    subgraph LEC["<b>Lectura</b>"]
        PR["<b>Proyección</b><br/>consume los eventos"]
        V[("<b>Vista</b><br/>forma de la consulta")]
    end
    U -->|"Ingreso de 50 €"| CMD
    CMD -->|"añade evento"| ES
    ES -.->|"asíncrono"| PR
    PR --> V
    U -->|"consulta"| V
    class U actor
    class CMD proceso
    class ES,V dato
    class PR proceso
    class ES foco
```

```nodos
U:
  titulo: Usuario
  texto: Escribe con comandos y lee de las vistas. Justo después de escribir, la vista puede no mostrar aún el cambio.
ESC:
  titulo: Lado de escritura
  texto: Valida y aplica las reglas de negocio.
LEC:
  concepto: cqrs
CMD:
  concepto: comando
ES:
  concepto: event-sourcing
PR:
  concepto: proyeccion
V:
  titulo: Vista de lectura
  texto: Tabla desnormalizada o índice con la forma justa para cada consulta. Se puede tirar y reconstruir desde los eventos.
```

## Cuándo no

Fowler es tajante con CQRS: para la mayoría de los sistemas **añade una complejidad arriesgada**, y conviene aplicarlo solo a partes concretas que lo necesiten, nunca a todo el sistema. Lo mismo vale para event sourcing:

| Situación | ¿Event sourcing o CQRS? |
|---|---|
| Un CRUD de fichas de clientes | No |
| Una contabilidad o un sistema financiero que exige auditoría completa | Puede encajar event sourcing |
| Lecturas con una forma muy distinta de las escrituras y mucha más carga | Puede encajar CQRS en esa parte |
| «Porque es moderno» | No |

## Puntos clave

- Event sourcing guarda los hechos y calcula el estado; el almacén de eventos es la fuente de verdad.
- Permite reconstruir el estado de cualquier momento y crear vistas nuevas con eventos antiguos.
- Cuesta: proyecciones, versiones de eventos, instantáneas y más complejidad.
- CQRS separa los modelos de escritura y de lectura; las proyecciones pueden ir por detrás.
- Fowler advierte que CQRS añade complejidad arriesgada en la mayoría de los sistemas: aplícalo solo donde haga falta.

## Referencias

- Martin Fowler, [Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html).
- Martin Fowler, [CQRS](https://martinfowler.com/bliki/CQRS.html).
- microservices.io, [Event sourcing](https://microservices.io/patterns/data/event-sourcing.html) y [CQRS](https://microservices.io/patterns/data/cqrs.html).
