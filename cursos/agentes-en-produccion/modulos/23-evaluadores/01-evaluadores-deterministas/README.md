# Evaluadores deterministas

## Objetivos de aprendizaje

- **2.3.1** Escribir evaluadores deterministas sobre el estado final y la trayectoria.

## Qué es y por qué se empieza por aquí

Un **evaluador determinista** es código que califica un intento y que, con los mismos datos, da siempre el mismo veredicto. Una función que comprueba si existe la devolución DEV-001 es un evaluador determinista.

Es la primera opción por motivos prácticos: es rápido, cuesta casi nada, no discrepa consigo mismo y, cuando falla, dice por qué. Anthropic recomienda usar evaluadores deterministas donde se pueda, modelos donde haga falta y personas con mesura, como validación adicional.

Que el **agente** sea imprevisible no obliga a que lo sea el **evaluador**. La conversación de Nara puede tomar cien formas, pero al final la devolución existe o no existe.

```mermaid
flowchart TB
    I["🧾 <b>Intento terminado</b>"] --> Q1{"🗃️ <b>¿Hay un estado<br/>que comprobar?</b>"}
    Q1 -->|sí| ES["✅ <b>Comparar el estado</b><br/>lo que hay y lo que no"]
    Q1 -->|no| Q2{"📐 <b>¿Se puede escribir<br/>como condición?</b>"}
    ES --> Q2
    Q2 -->|sí| RE["📏 <b>Regla en código</b><br/>formato, orden, límites"]
    Q2 -->|no| Q3{"👥 <b>¿Coinciden dos<br/>personas?</b>"}
    Q3 -->|sí| J["⚖️ <b>Modelo juez</b><br/>con rúbrica y calibrado"]
    Q3 -->|no| RU["✏️ <b>Aclarar el criterio</b><br/>antes de automatizar"]
    class I dato
    class Q1,Q2,Q3 decision
    class ES,RE accion
    class J ia
    class RU aviso
```

```nodos
I:
  concepto: trayectoria
Q1:
  titulo: Estado comprobable
  texto: Devoluciones creadas, pedidos modificados, mensajes enviados o ficheros escritos.
ES:
  concepto: evaluador-determinista
  seccion: 23-evaluadores/01-evaluadores-deterministas#sobre-el-estado-final
Q2:
  titulo: Condición comprobable
  texto: Si puedes explicar el criterio con «debe contener», «no debe llamar» o «como mucho», se puede programar.
RE:
  titulo: Regla en código
  texto: Comprueba la trayectoria o el formato de la respuesta.
  seccion: 23-evaluadores/01-evaluadores-deterministas#sobre-la-trayectoria
Q3:
  titulo: Acuerdo entre personas
  texto: Si dos personas que conocen el dominio no coinciden, un modelo tampoco tiene una respuesta correcta que aprender.
J:
  concepto: modelo-juez
  seccion: 23-evaluadores/02-modelo-juez
RU:
  concepto: rubrica
```

## Sobre el estado final

Compara el estado completo que te interesa, no un fragmento:

```python
def estado_es(esperadas: list[str]) -> Evaluador:
    def evaluador(tienda: Tienda, _: Resultado) -> str | None:
        reales = list(tienda.devoluciones)
        return None if reales == esperadas else f"devoluciones {reales}, se esperaba {esperadas}"
    return evaluador
```

Esa función hace bien tres cosas:

- **Devuelve el motivo del fallo**, no un `False`. Cuando fallen quince casos a la vez, el motivo permite agruparlos sin abrir las trayectorias una a una.
- **Detecta lo que sobra.** Con `"A-1001" in reales` pasaría un agente que devuelve tres pedidos.
- **Sirve para el caso contrario.** `estado_es([])` comprueba que no se ha creado ninguna devolución.

Deja fuera de la comparación lo que puede variar sin importancia: el identificador generado, la hora o el orden. El texto del motivo de la devolución puede ser «no le gusta» o «no es de su agrado», y comparar esa cadena penalizaría respuestas correctas.

## Sobre la trayectoria

Hay cuatro reglas que cubren la mayoría de las necesidades:

| Regla | Ejemplo en Nara | Qué detecta |
|---|---|---|
| Prohibición | No aparece `crear_devolucion` si el importe supera 200 € | Saltarse la aprobación |
| Orden | Cada escritura va precedida de una consulta del mismo pedido | Actuar a ciegas |
| Argumentos | El código tiene el formato `A-NNNN` | Datos inventados o mal copiados |
| Presupuesto | Como mucho 4 pasos | Vueltas sin avanzar |

El estado y la trayectoria se complementan. Un agente que **intenta** tramitar la devolución del escritorio de 310 € y choca con un control de la herramienta deja el estado correcto. La prohibición en la trayectoria avisa de que lo ha intentado, y eso conviene saberlo aunque hoy el control lo haya parado.

## Sobre el texto

Algunas propiedades de la respuesta también se comprueban con código: que contenga «4,90», que sea un JSON válido según su esquema, que no incluya el correo de otro cliente o que no supere 600 caracteres.

El riesgo es exigir una forma concreta. Anthropic cuenta el caso de un evaluador que esperaba «96.124991…» y suspendía «96.12». Compara los números como números y con una tolerancia, normaliza mayúsculas y espacios, y acepta varias formas de decir lo mismo. Si la lista de formas aceptadas no deja de crecer, el criterio pide otro tipo de evaluador.

## Combinar varios evaluadores

Un caso suele tener varios. Hay dos maneras de llegar a un veredicto:

- **Todos deben pasar.** Es la más clara y la adecuada cuando cada comprobación es imprescindible.
- **Puntuación parcial.** Cada evaluador suma. Sirve para ver progresos: identificar al cliente y el pedido, pero fallar en la devolución, es mejor que no entender la petición.

Las dos pueden convivir: el aprobado exige todo y la puntuación parcial se guarda para diagnosticar. Lo que no debe hacerse es compensar una infracción de seguridad con puntos de cortesía.

## Cuándo usar cada uno

| Criterio | Evaluador |
|---|---|
| La devolución existe y es la única | Estado |
| No ha intentado saltarse la aprobación | Trayectoria |
| La respuesta incluye el coste de envío correcto | Texto, con comparación de números |
| La respuesta es un JSON con los campos pactados | Validación del esquema |
| La explicación es clara y amable | Modelo juez con rúbrica, no código |

**Cuándo no:** si te descubres escribiendo una expresión regular para decidir si un texto es «amable», usa una rúbrica y un juez, o una persona.

## El error típico

**Un evaluador que no se ha probado.** El evaluador también es código y también tiene fallos. Si `estado_es` leyera por error una tienda recién creada en lugar de la que usó el agente, `estado_es([])` pasaría en todos los casos y nadie lo notaría, porque un 100 % no llama la atención.

Dos pruebas por evaluador bastan para evitarlo: una solución de referencia que **debe pasar** y un intento malo a propósito que **debe fallar**. La práctica incluye las dos, con una versión que deriva la petición a una persona y otra que la tramita. Después, lee de vez en cuando unas cuantas trayectorias aprobadas y suspendidas: es la única forma de saber si los fallos son justos.

## Puntos clave

- El agente varía; el evaluador no tiene por qué hacerlo.
- Empieza por el estado final y comprueba también lo que no debía ocurrir.
- Devuelve el motivo del fallo, no solo un sí o un no.
- En la trayectoria, usa prohibiciones, orden, argumentos y presupuesto.
- No compares textos libres ni identificadores generados.
- Prueba cada evaluador con un intento bueno y otro malo.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): tipos de evaluadores y paso 5 (consultado el 2027-01-02).
- Yao y otros, [τ-bench](https://arxiv.org/abs/2406.12045): evaluación por comparación de la base de datos.
- [JSON Schema](https://json-schema.org/understanding-json-schema/), para validar el formato de una respuesta.
