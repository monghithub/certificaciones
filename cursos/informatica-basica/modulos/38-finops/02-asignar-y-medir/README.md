# Asignar y medir

## Objetivos de aprendizaje

- **2.1** Asignar costes con una estrategia de etiquetas.
- **2.2** Distinguir *showback* de *chargeback*.
- **2.3** Calcular una métrica de economía unitaria.
- **2.4** Explicar qué aporta FOCUS.

## Asignar

**Asignar** es repartir cada euro a quien lo genera: equipo, producto, entorno. Se hace con cuentas separadas, etiquetas y reglas de reparto para lo compartido.

Una estrategia mínima de etiquetas:

| Etiqueta | Ejemplo | Responde a |
|---|---|---|
| `equipo` | `pagos` | ¿Quién responde de este gasto? |
| `producto` | `tienda` | ¿A qué negocio pertenece? |
| `entorno` | `produccion` | ¿Se puede apagar por la noche? |
| `centro-coste` | `cc-104` | ¿Quién lo paga? |

Lo importante es que sean **pocas, obligatorias y comprobadas** de forma automática al crear el recurso.

## Mostrar o repercutir

- ***Showback***: se **muestra** a cada equipo lo que cuesta, sin cobrarle.
- ***Chargeback***: el coste se **carga** a su presupuesto.

Se suele empezar por mostrar, porque cargar con datos poco fiables genera rechazo.

## Economía unitaria

El coste total dice poco si el negocio crece. La **economía unitaria** lo divide por una unidad de valor: coste por pedido, por usuario activo o por petición a un modelo.

**Ejemplo.** En enero, 12 000 € y 40 000 pedidos. En febrero, 15 000 € y 60 000 pedidos:

- Enero: 12 000 / 40 000 = **0,30 € por pedido**.
- Febrero: 15 000 / 60 000 = **0,25 € por pedido**.

El gasto subió un 25 %, pero cada pedido cuesta un 17 % menos: el sistema es **más** eficiente.

**En IA**, el coste de una petición se calcula con los tokens. Con precios de ejemplo de 2 € por millón de tokens de entrada y 8 € por millón de salida, una petición de 3000 tokens de entrada y 500 de salida cuesta 0,006 + 0,004 = **0,010 €**. Con 100 000 peticiones al mes, 1000 €.

```mermaid
flowchart LR
    F["<b>Factura</b>"]
    N["<b>FOCUS</b><br/>formato común"]
    A["<b>Asignación</b><br/>equipo y producto"]
    U["<b>Economía unitaria</b><br/>coste por pedido"]
    D["<b>Decisión</b>"]
    F --> N
    N --> A
    A --> U
    U --> D
    class F dato
    class N,A proceso
    class U idea
    class D decision
    class U foco
```

```nodos
F:
  titulo: Facturas
  texto: Cada proveedor usa su formato y sus nombres.
N:
  concepto: focus
A:
  concepto: asignacion-de-costes
U:
  concepto: economia-unitaria
D:
  titulo: Decisión
  texto: Con el coste por unidad se puede decidir si algo merece la pena.
```

## FOCUS

**FOCUS** (*FinOps Open Cost and Usage Specification*) es una especificación abierta que **normaliza** los datos de facturación de nube, IA, software como servicio y centros de datos. La versión vigente consultada es la **1.4**. Evita escribir un traductor por proveedor.

## Puntos clave

- Asignar es repartir cada euro a quien lo genera.
- Pocas etiquetas, obligatorias y comprobadas.
- *Showback* muestra; *chargeback* carga.
- La economía unitaria divide el coste por una unidad de valor.
- FOCUS normaliza las facturas de distintos proveedores.

## Referencias

- FinOps Foundation, [capacidades](https://www.finops.org/framework/capabilities/) y [marco](https://www.finops.org/framework/).
- [FOCUS](https://focus.finops.org/).
