# Sagas

## Objetivos de aprendizaje

- **3.1** Explicar por qué un proceso entre servicios no puede ser una transacción ACID.
- **3.2** Diseñar una saga con transacciones locales y compensaciones.
- **3.3** Comparar coreografía y orquestación.

## El problema

Crear un pedido implica reservar stock (servicio de inventario), cobrar (pagos) y programar el envío (envíos). Cada servicio tiene **su propia base de datos**. No hay una transacción ACID que abarque los tres, y bloquear recursos de varios servicios mientras dura el proceso sería lento y frágil.

## La idea: transacciones locales y compensaciones

Hector Garcia-Molina y Kenneth Salem propusieron las **sagas** en 1987 (*Sagas*, ACM SIGMOD) para transacciones de larga duración: dividirlas en una **secuencia de transacciones locales**, cada una confirmada por separado. Si un paso falla, los anteriores se deshacen con **transacciones compensatorias**.

| Paso | Acción | Compensación |
|---|---|---|
| 1 | Reservar stock | Liberar el stock |
| 2 | Cobrar | Devolver el cobro |
| 3 | Programar el envío | — (último paso) |

Una compensación **no es un `ROLLBACK`**: el paso ya se confirmó y otros pudieron verlo. Es una operación de negocio nueva que deshace su efecto (una devolución, no un cobro que «nunca existió»).

## Orquestación

Un **orquestador** dice a cada servicio qué hacer y, si algo falla, ejecuta las compensaciones en orden inverso:

```python
def saga_crear_pedido(pedido, importe, inventario, pagos, envios):
    pasos = [
        (lambda: inventario.reservar(pedido), lambda: inventario.liberar(pedido)),
        (lambda: pagos.cobrar(pedido, importe), lambda: pagos.devolver(pedido, importe)),
        (lambda: envios.programar(pedido), None),
    ]
    hechos = []
    for accion, compensacion in pasos:
        try:
            accion()
            hechos.append(compensacion)
        except Exception as e:
            for comp in reversed(hechos):
                if comp:
                    comp()
            return "CANCELADO"
    return "CONFIRMADO"
```

Ejecutado con un saldo de 100 €:

```text
pedido P1 de 60 EUR:
  stock reservado para P1
  cobrados 60 EUR
  envío programado para P1
 -> CONFIRMADO
pedido P2 de 80 EUR:
  stock reservado para P2
  fallo: saldo insuficiente para P2; compensando
  stock liberado para P2
 -> CANCELADO
```

Al final quedó reservado solo P1 y el saldo era 40 €: P2 no dejó rastro. En un sistema real, cada paso es un comando a otro servicio y el estado de la saga se guarda en la base de datos, para retomarla si el orquestador se reinicia.

```mermaid
sequenceDiagram
    participant O as Orquestador
    participant I as Inventario
    participant P as Pagos
    participant E as Envíos
    O->>I: reservar(P2)
    I-->>O: stock reservado
    O->>P: cobrar(P2, 80 €)
    P-->>O: fallo: saldo insuficiente
    Note over O: compensa en orden inverso
    O->>I: liberar(P2)
    I-->>O: stock liberado
    Note over O,E: Envíos no recibe nada: la saga termina CANCELADO
```

```nodos
O:
  concepto: orquestacion
I:
  titulo: Inventario
  texto: Paso 1. Su compensación es liberar el stock reservado.
P:
  titulo: Pagos
  texto: Paso 2. Aquí falla P2 por saldo insuficiente, así que se compensan los pasos ya confirmados.
E:
  titulo: Envíos
  texto: Paso 3, el último. No tiene compensación porque, si se llega a él, la saga ya ha terminado bien.
```

## Coreografía

Sin coordinador central: cada servicio **reacciona a los eventos** de los demás. Pedidos publica `PedidoCreado`; inventario reserva y publica `StockReservado`; pagos cobra y publica `PagoRealizado` o `PagoRechazado`; ante `PagoRechazado`, inventario libera el stock.

```mermaid
sequenceDiagram
    participant PE as Pedidos
    participant IN as Inventario
    participant PA as Pagos
    PE-)IN: PedidoCreado
    Note over IN: reserva el stock
    IN-)PA: StockReservado
    alt hay saldo
        PA-)PE: PagoRealizado
    else saldo insuficiente
        PA-)IN: PagoRechazado
        Note over IN: libera el stock (compensación)
    end
```

```nodos
PE:
  titulo: Pedidos
  texto: Publica PedidoCreado y no sabe quién reaccionará. Cada flecha es un evento publicado en el broker, no una llamada.
IN:
  titulo: Inventario
  texto: Reacciona a PedidoCreado reservando stock y a PagoRechazado liberándolo.
PA:
  concepto: coreografia
```

| | Orquestación | Coreografía |
|---|---|---|
| Dónde está el flujo | En el orquestador, en un solo sitio | Repartido entre los servicios |
| Acoplamiento | Los servicios dependen del orquestador | Cada servicio depende de los eventos de otros |
| Entender y depurar | Más fácil: el flujo está escrito | Más difícil al crecer el número de pasos |
| Encaja en | Procesos con muchos pasos o reglas | Procesos cortos, de dos o tres pasos |

## Diseñar compensaciones

- Cada paso necesita su compensación **antes** de escribir la saga.
- Las compensaciones deben ser **idempotentes** y poder reintentarse: se ejecutan después de fallos.
- Algunos pasos no se pueden compensar (un correo enviado). Ponlos al **final** de la saga, cuando ya no puede fallar nada.
- Durante la saga, otros pueden ver estados intermedios (el pedido «pendiente»): falta el aislamiento de ACID y hay que diseñarlo, por ejemplo con estados explícitos.

## Puntos clave

- Un proceso entre varios servicios no cabe en una transacción ACID.
- Una saga es una secuencia de transacciones locales con compensaciones (Garcia-Molina y Salem, 1987).
- Una compensación es una operación de negocio que deshace el efecto, no un `ROLLBACK`.
- Orquestación: un coordinador con el flujo escrito. Coreografía: servicios que reaccionan a eventos.
- Las compensaciones deben ser idempotentes; lo que no se puede compensar va al final.

## Referencias

- Hector Garcia-Molina y Kenneth Salem, [Sagas](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf) (ACM, 1987).
- microservices.io, [Pattern: Saga](https://microservices.io/patterns/data/saga.html).
- Microsoft, [Compensating Transaction pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction) y [Saga pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga).
