# Qué es código limpio

## Objetivos de aprendizaje

- **1.1** Explicar por qué la calidad interna del código se mide por lo que cuesta entenderlo y cambiarlo.
- **1.2** Elegir nombres que revelen la intención y sustituir números mágicos por constantes con nombre.
- **1.3** Escribir funciones pequeñas que hacen una sola cosa a un mismo nivel de abstracción.
- **1.4** Distinguir los cuatro tipos de deuda técnica y decidir cuándo pagarla.

Todo el tema trabaja sobre la misma función de pedidos, comprobada con Python 3.12, ruff 0.17.6, radon 6.0.1 y pytest 9.2.

## Para qué sirve el código limpio

Al ordenador le da igual cómo se llamen las variables: el código limpio y el sucio dan el mismo resultado. La diferencia la paga **quien tiene que cambiarlo**. Martin Fowler lo explica con la **deuda técnica**: si con un código claro una función nueva costaría cuatro días y con el actual cuesta seis, esos dos días son los **intereses** de la deuda, y se pagan en cada cambio.

Por eso el código limpio no es un estilo ni una cuestión de gusto. Es una propiedad que se mide por lo que cuesta **leerlo**, **entenderlo** y **cambiarlo sin romperlo**.

## El punto de partida

Esta es la función heredada que se limpia a lo largo del tema. Calcula el total de un pedido: IVA según el tipo de producto, descuento para clientes VIP y gastos de envío.

```python
def calc(p, c, t):
    # calcula el total
    tot = 0
    for i in p:
        if i["tipo"] == "libro":
            tot = tot + i["precio"] * i["cant"] * 1.04
        elif i["tipo"] == "comida":
            tot = tot + i["precio"] * i["cant"] * 1.10
        else:
            tot = tot + i["precio"] * i["cant"] * 1.21
    if c != None:
        if c["vip"] == True:
            if tot > 100:
                tot = tot * 0.9
            else:
                tot = tot * 0.95
        if c["pais"] != "ES":
            if t == 1:
                tot = tot + 15
            else:
                tot = tot + 25
        else:
            if t == 1:
                tot = tot + 5
            else:
                if tot < 50:
                    tot = tot + 3.5
    return round(tot, 2)
```

Funciona, pero obliga a deducir demasiado. ¿Qué son `p`, `c` y `t`? ¿Qué significa `t == 1`? ¿Por qué 1.04, y por qué 50?

## Nombres que revelan la intención

Un buen nombre responde a **para qué sirve** algo, sin que haga falta leer cómo se usa.

| Antes | Después | Qué se gana |
|---|---|---|
| `calc(p, c, t)` | `total_pedido(lineas, cliente, tipo_envio)` | Se sabe qué calcula y qué recibe sin leer el cuerpo |
| `tot` | `importe` | Una palabra del negocio |
| `i` | `linea` | `i` sugiere un índice, y es una línea del pedido |
| `t == 1` | `tipo_envio == URGENTE` | El 1 tenía un significado que solo estaba en la cabeza del autor |
| `1.04`, `1.10`, `1.21` | `IVA = {"libro": 1.04, "comida": 1.10}` y `IVA_GENERAL = 1.21` | Los tipos de IVA tienen nombre y están en un solo sitio |
| `50`, `100` | `ENVIO_GRATIS_DESDE`, `VIP_DESCUENTO_MAYOR_DESDE` | El límite dice qué regla aplica |

Un literal sin nombre cuyo significado hay que adivinar es un **número mágico**. No todos los literales lo son: en la versión final quedan `15`, `25` o `0.95` dentro de `gastos_de_envio` y `descuento_vip`, donde el nombre de la función ya dice qué son. Sustituirlo por una constante tiene una ventaja más: cuando cambie el IVA, se cambia en un único sitio.

Dos detalles de estilo vienen de PEP 8, la guía de estilo de Python: las funciones y variables en `minusculas_con_guiones` y las constantes de módulo en `MAYUSCULAS_CON_GUIONES`.

**Comentarios.** `# calcula el total` repite lo que ya dice el nombre (o debería decirlo). Un buen comentario explica **por qué**, que es lo que el código no puede contar. En la versión final queda uno:

```python
calc = total_pedido  # nombre antiguo, mientras se migran las llamadas
```

| Situación | Opción |
|---|---|
| Un nombre necesita un comentario para entenderse | Cambia el nombre |
| Un literal con significado de negocio | Constante con nombre |
| Una variable de dos líneas de alcance | Un nombre corto basta |
| Una decisión rara pero intencionada (un límite legal, un fallo de otra biblioteca) | Comentario que explique por qué |

## Funciones pequeñas que hacen una cosa

`calc` toma **tres decisiones distintas**: el IVA de cada línea, el descuento VIP y los gastos de envío. Las mezcla en 28 líneas, con hasta cinco niveles de sangría. Separadas en funciones con nombre, la función principal se lee como un resumen:

```python
def total_pedido(lineas, cliente, tipo_envio):
    importe = subtotal_con_iva(lineas)
    if cliente is None:
        return round(importe, 2)
    if cliente["vip"]:
        importe = descuento_vip(importe)
    importe += gastos_de_envio(importe, cliente["pais"], tipo_envio)
    return round(importe, 2)
```

Cada línea está al **mismo nivel de abstracción**: habla de subtotales, descuentos y envíos, no de multiplicar precios por cantidades. Quien quiera el detalle del envío entra en `gastos_de_envio`; quien no, no lo necesita.

| Situación | Opción |
|---|---|
| Un bloque necesita un comentario para decir qué hace | Extráelo a una función con ese nombre |
| La función mezcla detalles de bajo nivel con pasos de alto nivel | Separa los pasos |
| La función es corta y se lee de corrido | Déjala; trocearla más no aporta |
| La función extraída necesitaría un nombre como `paso2` o `auxiliar` | No es una idea propia: no la extraigas |

## Deuda técnica

No toda la deuda es igual. Fowler la clasifica en un cuadrante según dos preguntas: ¿se sabía que se contraía? ¿fue una decisión sensata?

```mermaid
flowchart TB
    subgraph DEL["<b>Deliberada</b><br/>se sabe al contraerla"]
        DI["<b>Imprudente</b><br/>«no hay tiempo para diseñar»"]
        DP["<b>Prudente</b><br/>«publicamos ya y la pagamos después»"]
    end
    subgraph INA["<b>Inadvertida</b><br/>se descubre después"]
        II["<b>Imprudente</b><br/>«¿qué es separar en capas?»"]
        IP["<b>Prudente</b><br/>«ahora sabemos cómo había que hacerlo»"]
    end
    class DI,II aviso
    class DP,IP decision
    class DP,IP foco
```

```nodos
DEL:
  titulo: Deuda deliberada
  texto: El equipo sabe que la contrae y decide hacerlo.
DI:
  titulo: Deliberada e imprudente
  texto: Se sabe hacerlo bien pero se elige «rápido y sucio» pensando que no hay tiempo. Casi siempre sale más caro, porque los intereses empiezan a pagarse enseguida.
DP:
  concepto: deuda-tecnica
INA:
  titulo: Deuda inadvertida
  texto: El equipo no sabía que la estaba contrayendo.
II:
  titulo: Inadvertida e imprudente
  texto: El equipo no conoce las prácticas de diseño y acumula deuda sin darse cuenta. Se combate con formación y revisión de código.
IP:
  titulo: Inadvertida y prudente
  texto: Ocurre incluso a los buenos equipos. Al terminar entienden mejor el problema y ven cómo debería haber sido el diseño.
```

La deuda **prudente** puede tener sentido. Publicar antes y pagar después es una decisión de negocio razonable si se paga de verdad. Además, no toda la deuda merece pagarse. Según Fowler, la de una zona que casi nadie toca puede no compensar, porque sus intereses son pequeños. La que conviene pagar primero es la del código que **se cambia a menudo**.

| Situación | Opción |
|---|---|
| Código que se toca cada semana y cuesta entender | Pagar la deuda: refactorizar al pasar por él |
| Código estable que nadie toca | Dejarlo como está |
| Plazo real e inamovible | Deuda deliberada y prudente, anotada para pagarla después |
| «No hay tiempo para hacerlo bien» como norma | Deuda imprudente: el retraso llega en el siguiente cambio |

## Puntos clave

- El código limpio se mide por lo que cuesta entenderlo y cambiarlo, no por el gusto de quien lo escribe.
- La deuda técnica se paga en intereses: el esfuerzo extra de cada cambio sobre código confuso.
- Un buen nombre dice para qué sirve algo; si necesita un comentario para entenderse, cambia el nombre.
- Los números mágicos se sustituyen por constantes con nombre, que además quedan en un solo sitio.
- Los comentarios explican por qué, no qué.
- Una función hace una cosa y se lee a un mismo nivel de abstracción; la principal queda como un resumen.
- La deuda puede ser deliberada o inadvertida, y prudente o imprudente; conviene pagar primero la del código que más se toca.

## Referencias

- Martin Fowler, [Technical Debt](https://martinfowler.com/bliki/TechnicalDebt.html) y [Technical Debt Quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html).
- Refactoring.com, [Replace Magic Literal](https://refactoring.com/catalog/replaceMagicLiteral.html).
- Python, [PEP 8: Style Guide for Python Code](https://peps.python.org/pep-0008/).
