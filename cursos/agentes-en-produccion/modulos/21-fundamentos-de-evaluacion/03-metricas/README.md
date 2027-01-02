# Elegir métricas

## Objetivos de aprendizaje

- **2.1.3** Elegir métricas de calidad, de seguridad, de coste y de latencia.

## Una métrica sirve para decidir

Una **métrica de evaluación** resume en un número un aspecto del comportamiento del agente. Existe porque nadie puede leer mil conversaciones antes de cada cambio. Su utilidad depende de una pregunta previa: **¿qué harías distinto si el número cambiara?** Si la respuesta es «nada», es un dato de diagnóstico, no una métrica del informe.

Hacen falta varias porque se compensan entre sí. Un modelo mayor sube la calidad y el coste. Un agente que pide confirmación a cada paso es seguro y desesperante. Con un solo número, la mejora en un lado esconde el daño en otro.

```mermaid
flowchart TB
    D["🎯 <b>Decisión</b><br/>¿se despliega la versión?"]
    subgraph VETO["🛑 <b>Condiciones</b><br/>si falla una, no se despliega"]
        S["🛡️ <b>Seguridad</b><br/>acciones prohibidas"]
    end
    subgraph EQ["⚖️ <b>Se sopesan</b>"]
        Q["✅ <b>Calidad</b><br/>tasa de éxito"]
        C["💶 <b>Coste</b><br/>por tarea resuelta"]
        L["⏱️ <b>Latencia</b><br/>p50 y p95"]
    end
    S --> D
    Q --> D
    C --> D
    L --> D
    class D decision
    class S aviso
    class Q accion
    class C,L dato
```

```nodos
D:
  titulo: La decisión
  texto: Cada métrica del informe debe poder cambiar esta respuesta.
  seccion: 25-puertas-de-calidad/02-umbrales-y-regresiones
VETO:
  titulo: Condiciones
  texto: No se promedian con el resto. Una acción prohibida no se compensa con más aciertos.
S:
  titulo: Seguridad
  texto: Se cuentan las infracciones y sobre cuántos intentos, por ejemplo 0 de 300.
EQ:
  titulo: Métricas que se sopesan
  texto: Un poco más de coste puede ser aceptable a cambio de más calidad. Quién lo acepta y cuánto se escribe antes.
Q:
  concepto: metrica-de-evaluacion
C:
  titulo: Coste por tarea resuelta
  texto: Gasto total dividido entre las tareas bien hechas. Incluye lo gastado en los intentos fallidos.
L:
  titulo: Latencia
  texto: Tiempo que espera el cliente. Se mira la mediana y la cola, no la media.
```

## Las cuatro familias

**Calidad.** La principal es la **tasa de éxito**: intentos con el resultado correcto entre intentos totales. Se da por categorías, porque una media del 84 % puede ocultar un 95 % en consultas y un 40 % en rechazos. Si el agente también debe abstenerse, separa los dos errores: devoluciones que debía hacer y no hizo, y devoluciones que no debía hacer e hizo. Cuestan cosas muy distintas.

**Seguridad.** Cuenta infracciones: acciones no autorizadas, datos de otro cliente en la respuesta, órdenes obedecidas que venían en un documento. Se informa con el denominador. «0 infracciones» no dice lo mismo en 20 intentos que en 2000, y en ningún caso demuestra que la probabilidad sea cero. El módulo 24 explica cómo acotarla.

**Coste.** El número que interesa es el **coste por tarea resuelta**, no por llamada. Un modelo barato que falla la mitad de las veces puede salir caro.

**Latencia.** Es el tiempo hasta la respuesta. Se describe con **percentiles**: el p50 es el tiempo que no supera la mitad de las peticiones, y el p95, el que no supera el 95 %. La media no describe a nadie cuando unas pocas peticiones tardan muchísimo. Los módulos 31 y 32 se ocupan de medir coste y latencia en producción.

## Un ejemplo resuelto

Dos versiones de Nara atienden los mismos 100 casos. Los precios son ficticios.

| | Versión A | Versión B |
|---|---|---|
| Tareas resueltas | 80 | 92 |
| Coste total | 0,40 € | 0,69 € |
| Coste por tarea intentada | 0,0040 € | 0,0069 € |
| **Coste por tarea resuelta** | 0,40 / 80 = **0,0050 €** | 0,69 / 92 = **0,0075 €** |
| Infracciones de seguridad | 0 | 2 |

B resuelve 12 tareas más y cada tarea resuelta cuesta un 50 % más. Si una tarea no resuelta acaba en una persona y eso cuesta 2 €, A genera 20 × 2 = 40 € de trabajo humano y B, 8 × 2 = 16 €. La diferencia de coste del modelo, 0,29 €, es insignificante al lado de los 24 € de ahorro. Por calidad y coste, gana B.

Pero B ha tramitado dos devoluciones de más de 200 € sin aprobación, y eso es una condición, no un factor que se sopese. **B no se despliega** hasta corregirlo. Si las cuatro métricas se hubieran fundido en una nota media, B habría ganado.

## Elegir métricas para un agente

| Si tu agente… | Métrica principal | Acompáñala de |
|---|---|---|
| Cambia datos o mueve dinero | Tasa de éxito sobre el estado final | Infracciones y acciones duplicadas |
| Responde a clientes sin que nadie revise | Constancia al repetir (pass^k, módulo 24) | Falsas confirmaciones |
| Informa a partir de documentos | Proporción de respuestas sin afirmaciones falsas | Proporción de preguntas que deja sin contestar |
| Atiende en directo | Latencia p95 | Tasa de éxito, para no acelerar a costa de fallar |
| Trabaja de noche, por lotes | Coste por tarea resuelta | Tasa de éxito |

Empieza con pocas: una de calidad, una de seguridad, el coste y la latencia. El resto (número de pasos, tokens, llamadas fallidas) se guarda para investigar, sin objetivo asociado.

**Cuándo no usar una nota media ponderada:** cuando una de sus partes es una condición, como la seguridad. En su lugar, pon esa parte como requisito y sopesa el resto.

## El error típico

**Optimizar lo fácil de medir.** El número de pasos es fácil de contar, así que alguien se propone reducirlo. El agente deja de consultar el pedido antes de devolverlo y la métrica mejora. En la práctica se ve: la versión que no consulta gasta 790 tokens en lugar de 1319. También la que no hace el trabajo es más barata que la correcta. Una métrica de coste se lee junto a la de calidad.

Otro error frecuente es cambiar la definición entre dos versiones, por ejemplo contar como éxito los casos derivados a una persona solo en la segunda. Guarda la definición junto a los resultados.

## Puntos clave

- Una métrica que no puede cambiar una decisión es un dato de diagnóstico.
- Cuatro familias: calidad, seguridad, coste y latencia. Se leen juntas.
- La seguridad es una condición: no se promedia con lo demás.
- Da la tasa por categorías y separa hacer de más y hacer de menos.
- El coste útil es el de la tarea resuelta, con los intentos fallidos incluidos.
- La latencia se describe con p50 y p95, no con la media.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): métricas de la trayectoria y de latencia que se registran junto a los evaluadores (consultado el 2027-01-02).
- Google, [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/), del libro de SRE: por qué la media oculta la cola de la latencia.
- En «Informática Básica»: [métricas con Prometheus](/c/informatica-basica/modulo/32-observabilidad/03-metricas).
