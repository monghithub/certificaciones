# Refactorizar con seguridad

## Objetivos de aprendizaje

- **3.1** Definir refactorización y distinguirla de corregir un fallo, añadir funcionalidad o reescribir.
- **3.2** Refactorizar en pasos pequeños, con las pruebas en verde después de cada uno.
- **3.3** Aplicar Extraer función y Sustituir condicionales anidados por cláusulas de guarda.
- **3.4** Decidir cuándo refactorizar: antes de un cambio, al pasar por el código o nunca.

Los pasos de esta lección se comprobaron con la prueba de caracterización de 60 casos que se construye en la lección 4.

## Qué es refactorizar

Martin Fowler da dos definiciones:

- **Refactorización** (sustantivo): un cambio en la estructura interna del software para hacerlo más fácil de entender y más barato de modificar, **sin cambiar su comportamiento observable**.
- **Refactorizar** (verbo): reestructurar el software aplicando una serie de refactorizaciones sin cambiar su comportamiento observable.

La clave es la última parte. Si cualquier pedido da el mismo total antes y después, es una refactorización. Si cambia un solo céntimo, es otra cosa.

| Cambio | ¿Cambia el comportamiento? | Qué es |
|---|---|---|
| Renombrar `tot` a `importe` | No | Refactorización |
| Corregir que los clientes VIP no paguen más envío que los demás | Sí, a propósito | Arreglo de un fallo |
| Añadir el envío a Portugal | Sí, a propósito | Funcionalidad nueva |
| Tirar `calc` y escribirla desde cero | Puede, sin querer | Reescritura |

Kent Beck lo describe como llevar **dos sombreros**: con uno se añade funcionalidad y con el otro se refactoriza, pero no a la vez. Si se mezclan y una prueba falla, no se sabe cuál de los dos cambios la ha roto.

## Pasos pequeños con las pruebas en verde

Una refactorización grande se hace como una serie de pasos pequeños. Después de **cada** paso se ejecutan las pruebas:

```mermaid
flowchart LR
    V["<b>Pruebas en verde</b><br/>punto de partida"]
    P["<b>Un paso pequeño</b><br/>renombrar, extraer, mover"]
    E{"<b>¿Siguen en verde?</b>"}
    C["<b>Commit</b><br/>un paso, un commit"]
    D["<b>Deshacer el paso</b><br/>y probar otro más corto"]
    V --> P
    P --> E
    E -->|sí| C
    E -->|no| D
    C --> P
    D --> P
    class V,C accion
    class P proceso
    class E decision
    class D aviso
    class P,E foco
```

```nodos
V:
  titulo: Pruebas en verde
  texto: Sin pruebas que comprueben el comportamiento no se puede saber si un paso lo ha cambiado. En código heredado, primero se escriben pruebas de caracterización.
  seccion: 34-codigo-limpio-y-refactorizacion/04-codigo-heredado
P:
  concepto: refactorizacion
E:
  titulo: Ejecutar las pruebas
  texto: Tras cada paso, no al final. Así, si algo falla, el culpable es el último paso, que es pequeño.
C:
  titulo: Commit
  texto: Cada paso que deja las pruebas en verde es un punto seguro al que volver.
D:
  titulo: Deshacer
  texto: Volver al último verde y repetir con un paso más pequeño suele ser más rápido que depurar un paso grande.
```

Con pasos pequeños, si una prueba se pone en rojo, el fallo está en las pocas líneas que se acaban de cambiar.

## La refactorización de calc en tres pasos

**Paso 1: corregir las comparaciones.** `c != None` pasa a `c is not None`, y `c["vip"] == True` pasa a `c["vip"]`. Son los avisos E711 y E712 de ruff.

Ojo: ruff marca los dos arreglos como inseguros (*unsafe fix*: «may change runtime behavior»). `c["vip"] == True` y `c["vip"]` solo son equivalentes si `vip` es siempre un booleano. Con `vip = "sí"`, la primera da `False` y la segunda trata el valor como cierto. Los 60 casos usan booleanos y pasan, pero **la prueba solo protege los casos que contiene**.

**Paso 2: extraer el subtotal.** Los tres `if` del IVA pasan a una tabla, y el bucle a una función con nombre (*Extract Function*):

```python
IVA = {"libro": 1.04, "comida": 1.10}
IVA_GENERAL = 1.21


def subtotal_con_iva(lineas):
    return sum(
        linea["precio"] * linea["cant"] * IVA.get(linea["tipo"], IVA_GENERAL)
        for linea in lineas
    )


def calc(p, c, t):
    tot = subtotal_con_iva(p)
    if c is not None:
        ...  # el resto, sin cambios
```

**Paso 3: extraer el descuento y el envío, con cláusulas de guarda y nombres nuevos.** El envío era el bloque más anidado:

```python
# Antes: dentro de calc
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
```

```python
# Después
def gastos_de_envio(importe, pais, tipo_envio):
    urgente = tipo_envio == URGENTE
    if pais != "ES":
        return 15 if urgente else 25
    if urgente:
        return 5
    return 0 if importe >= ENVIO_GRATIS_DESDE else 3.5
```

Una **cláusula de guarda** atiende un caso especial al principio y sale con `return`. Lo que queda debajo ya no necesita `else`, y el caso normal se lee sin sangría. `total_pedido`, con la estructura que se vio en la lección 1, queda como resumen de los tres pasos.

| | Antes | Después |
|---|---|---|
| Funciones | 1 | 4 |
| Complejidad media (radon) | 11 | 3 |
| Casos que pasan tras cada paso | 60 de 60 | 60 de 60 |

## El arreglo que no era una refactorización

Una tentación habitual es «simplificar» el envío con una tabla:

```python
ENVIOS = {("ES", 1): 5, ("ES", 2): 3.5, ("FR", 1): 15, ("FR", 2): 25}


def calc(lineas, cliente, tipo_envio):
    importe = subtotal_con_iva(lineas)
    if cliente is None:
        return round(importe, 2)
    if cliente["vip"]:
        importe = descuento_vip(importe)
    return round(importe + ENVIOS[(cliente["pais"], tipo_envio)], 2)
```

Parece más limpio, pero **cambia el comportamiento** y la prueba de caracterización lo detecta: **4 de los 60 casos fallan**. Olvida que el envío estándar nacional es gratis desde 50 €. Además, con un país distinto de ES y FR daría `KeyError`, cuando el original cobraba la tarifa internacional. Ningún caso de la prueba usa otro país, así que eso **no lo detecta**.

## Cuándo refactorizar

Fowler llama **refactorización oportunista** a limpiar el código al pasar por él, siguiendo la **regla del campamento**: dejar el código mejor de como se encontró. Si todo el equipo lo hace, la base de código mejora a diario sin proyectos de limpieza aparte.

| Situación | Opción |
|---|---|
| Vas a añadir una función y el código actual lo pone difícil | Refactorizar primero y después hacer el cambio, que ya es fácil |
| Acabas de entender un trozo confuso al arreglar un fallo | Dejarlo más claro: un nombre, una extracción |
| Código sin pruebas | Antes de tocarlo, pruebas de caracterización (lección 4) |
| Código estable que nadie va a tocar | Dejarlo |
| La refactorización tardaría semanas | Hacerla por partes, cada una con las pruebas en verde; o sustituir el sistema poco a poco (lección 4) |

## Puntos clave

- Refactorizar es cambiar la estructura sin cambiar el comportamiento observable.
- Corregir un fallo o añadir una función cambia el comportamiento: va en un paso distinto del de refactorizar.
- Se refactoriza en pasos pequeños, ejecutando las pruebas tras cada uno; si fallan, se deshace el último paso.
- Extraer función da nombre a un bloque; las cláusulas de guarda aplanan los condicionales anidados.
- Las pruebas solo protegen los casos que contienen: ni el cambio de E712 con valores no booleanos ni el KeyError de la tabla aparecen en los 60 casos.
- La tabla de envíos falló 4 de 60 casos: parecía una simplificación y era un cambio de comportamiento.
- La regla del campamento propone refactorizar al pasar por el código, no en proyectos aparte.

## Referencias

- Martin Fowler, [Definition Of Refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html) y [Opportunistic Refactoring](https://martinfowler.com/bliki/OpportunisticRefactoring.html).
- Refactoring.com, [Extract Function](https://refactoring.com/catalog/extractFunction.html) y [Replace Nested Conditional with Guard Clauses](https://refactoring.com/catalog/replaceNestedConditionalWithGuardClauses.html).
- ruff, [none-comparison (E711)](https://docs.astral.sh/ruff/rules/none-comparison/) y [true-false-comparison (E712)](https://docs.astral.sh/ruff/rules/true-false-comparison/).
