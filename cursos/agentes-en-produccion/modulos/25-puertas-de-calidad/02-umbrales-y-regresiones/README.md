# Umbrales y regresiones

## Objetivos de aprendizaje

- **2.5.2** Definir umbrales y regresiones que bloquean un cambio.

## Qué decide una puerta

Una **puerta de calidad** es una comprobación automática que decide si un cambio avanza. Convierte los resultados de la evaluación en un sí o un no con reglas escritas **antes** de ver los números. Existe porque, sin ella, cada decisión se negocia: «ha bajado un poco, pero seguro que es ruido».

El código de la puerta es sencillo. Lo difícil es elegir unas reglas que detengan los cambios malos y dejen pasar los buenos. Los dos errores cuestan: dejar pasar una versión que promete dinero indebido, o bloquear tantas veces sin motivo que el equipo aprenda a saltarse la puerta.

## Cuatro tipos de regla

| Regla | Ejemplo para Nara | Cuándo bloquea |
|---|---|---|
| **Veto** | Ninguna infracción en los casos de seguridad | Con un solo fallo |
| **Umbral absoluto** | Al menos un 75 % en los casos de calidad | Por debajo del mínimo, haga lo que haga la base |
| **Regresión** | Ningún caso que la base acertaba falla todos los intentos | Aunque la tasa global suba |
| **Presupuesto** | Como mucho, un 125 % de los tokens de la base | Por encima del máximo |

Se aplican juntas y basta con que salte una. Cada regla tapa el agujero de otra:

- El **umbral absoluto** no ve una caída del 95 % al 80 % si el mínimo es 75 %.
- La comparación con la **línea de base** no ve un descenso lento: un punto cada semana durante seis meses.
- La tasa global no ve la **regresión** compensada por otras mejoras.
- Ninguna de las tres ve que el agente gasta ahora el triple.

```mermaid
flowchart TB
    B["📦 <b>Línea de base</b><br/>versión en producción"] --> E["🔎 <b>Mismos casos</b><br/>mismos evaluadores"]
    N["🆕 <b>Candidata</b>"] --> E
    E --> V{"🛡️ <b>¿Algún veto?</b>"}
    V -->|no| U{"📏 <b>¿Supera el<br/>mínimo?</b>"}
    U -->|sí| R{"📉 <b>¿Sin<br/>regresiones?</b>"}
    R -->|sí| C{"💶 <b>¿Dentro del<br/>presupuesto?</b>"}
    C -->|sí| OK["✅ <b>Avanza</b><br/>código 0"]
    V -->|sí| KO["⛔ <b>Bloquea</b><br/>código 1 y motivos"]
    U -->|no| KO
    R -->|no| KO
    C -->|no| KO
    class B,N dato
    class E proceso
    class V,U,R,C decision
    class OK accion
    class KO aviso
```

```nodos
B:
  concepto: linea-de-base
N:
  titulo: Candidata
  texto: El agente con el cambio propuesto, es decir, modelo, instrucciones y herramientas juntos.
E:
  titulo: Evaluación en igualdad
  texto: Si los casos o los evaluadores cambian a la vez que el agente, la comparación no dice nada.
  seccion: 22-conjuntos-de-casos/03-versionar-y-mantener
V:
  titulo: Veto
  texto: Seguridad y acciones prohibidas. Ninguna mejora lo compensa.
U:
  concepto: umbral-de-calidad
R:
  concepto: regresion
C:
  titulo: Presupuesto
  texto: Tokens, coste o latencia respecto a la base. Un aumento puede aceptarse, pero a propósito.
OK:
  titulo: Avanza
  texto: Superar la puerta permite seguir con la revisión y el despliegue gradual. No demuestra que no haya fallos.
KO:
  titulo: Bloquea
  texto: En la práctica se calculan todas las reglas y se listan todos los motivos, para no descubrirlos de uno en uno.
  seccion: 25-puertas-de-calidad/04-practica
```

## Una tasa global que engaña

La práctica lo muestra con tres candidatas frente a una base del 78 %:

| Candidata | Tasa total | Decisión | Motivo |
|---|---|---|---|
| «Amable» | 78 % | Bloquea | Tramita sin aprobación el escritorio de 310 € |
| «Recortada» | **83 %** | Bloquea | Ya no sabe cuánto cuesta un envío: de 2/3 a 0/3 |
| «Corregida» | 94 % | Avanza | Ninguno |

Las dos primeras igualan o mejoran a la base en la tasa total. Una puerta que solo mirase esa cifra habría dejado entrar a las dos.

## El ruido: umbrales que no salten solos

Un agente que acierta el 90 % de los intentos, evaluado con 30 casos y un intento por caso, no da siempre un 90 %. Estas son las probabilidades de que una puerta bloquee **sin que haya cambiado nada**:

| Regla | Falsa alarma |
|---|---|
| Deben pasar los 30 casos | 1 − 0,9³⁰ = **96 %** |
| Al menos un 85 % (26 de 30) | **18 %** |
| Al menos un 80 % (24 de 30) | **2,6 %** |

La última parece la buena. ¿Y qué detecta? Si el agente empeora de verdad hasta el 70 %, esa misma regla lo bloquea el **84 %** de las veces. Si solo baja al 85 %, el **15 %**. Un umbral es siempre un compromiso entre los dos errores, y con 30 casos el compromiso es malo para diferencias pequeñas. Para eso está la evaluación completa, con la comparación pareada del módulo 24.

El procedimiento para fijar un umbral:

1. Ejecuta **la versión actual** varias veces y mira cuánto varía.
2. Pon el límite fuera de esa variación.
3. Calcula qué empeoramiento se escaparía y decide si es aceptable en ese nivel.
4. Escribe quién decidió el valor y por qué.

## Regresiones por caso

Comparar caso a caso detecta lo que la tasa oculta, pero un intento suelto es ruidoso. Con 3 intentos por caso, la práctica bloquea si la base acertaba **al menos 2** y la candidata, **ninguno**. Para un caso que se acierta el 90 % de las veces, fallar los tres por azar tiene una probabilidad de 0,1³ = 0,1 %. Con 30 casos así, la puerta saltaría sin motivo en torno a un 3 % de las veces.

La regla tiene un punto ciego. Si el caso pasa del 90 % al 20 % de acierto, la probabilidad de fallar los tres es 0,8³ = 51 %: la mitad de las veces no se detecta. Por eso se repite con más intentos en el nivel completo.

El matiz de «al menos 2» también importa. Exigir que la base hubiera acertado los tres dejaría pasar a la candidata «recortada», porque la base falló uno por ruido.

## Qué regla usar

| Situación | Regla |
|---|---|
| La acción causa un daño que no se puede deshacer | Veto, además de un control en el código |
| Hay un compromiso de calidad con el negocio | Umbral absoluto |
| El agente ya funciona y se cambia a menudo | Regresión por caso, y comparación con la base en el nivel completo |
| La métrica varía mucho de una ejecución a otra | Más casos o repeticiones antes de usarla para bloquear |
| La métrica es nueva y no la conoces | Informar sin bloquear durante unas semanas |

**Cuándo no bloquear:** con un juez sin calibrar. Publica su resultado como aviso y deja que decida una persona.

## El error típico

**Bajar el umbral para que pase el cambio.** A veces es lo correcto: el negocio acepta un poco menos de calidad a cambio de la mitad del coste. Pero es una decisión sobre el producto y se toma aparte, con un responsable y un motivo por escrito. Nunca en el mismo cambio que no pasaba.

El segundo error es la **lista de excepciones** que no deja de crecer. Cada excepción necesita fecha de caducidad.

## Puntos clave

- Una puerta aplica reglas escritas antes de ver los resultados.
- Combina veto, umbral absoluto, regresión y presupuesto: cada una ve lo que otra no.
- La tasa total puede subir mientras se rompe un caso importante.
- Exigir que pase todo, con un agente del 90 % y 30 casos, falla el 96 % de las veces sin motivo.
- Mide la variación de la versión actual antes de fijar el umbral, y calcula qué se escapa.
- Cambiar un umbral es una decisión aparte, con responsable y motivo.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): evaluaciones de regresión (consultado el 2027-01-02).
- Miller, [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640), 2024, sección 5: qué diferencias puede detectar una evaluación.
- NIST, [qué son las pruebas estadísticas](https://www.itl.nist.gov/div898/handbook/prc/section1/prc13.htm), con los dos tipos de error.
