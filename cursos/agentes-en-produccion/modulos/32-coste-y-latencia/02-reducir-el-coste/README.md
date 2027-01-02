# Reducir el coste

## Objetivos de aprendizaje

- **3.2.2** Reducir el coste con caché, elección de modelo y menos contexto.

## Por dónde empezar

Hay tres palancas. Conviene probarlas en este orden, de menos a más riesgo para la calidad:

1. **Caché de prefijo:** pagar menos por lo que se repite. No cambia lo que lee el modelo.
2. **Menos contexto:** mandar menos. Bien hecho, mejora también la calidad; mal hecho, quita un dato que hacía falta.
3. **Elección de modelo:** usar uno más barato donde basta. Es la que más ahorra y la que más puede empeorar los resultados.

Después de cada una se pasan las evaluaciones. Un ahorro que baja la tasa de resolución puede no ser un ahorro.

## Caché de prefijo

Para procesar una petición, el modelo recorre todos los tokens de entrada. Si dos peticiones **empiezan exactamente igual**, el servidor puede reutilizar el trabajo ya hecho sobre ese comienzo. Eso es la **caché de prefijo** (*prompt caching*).

Un agente es un caso ideal: las herramientas y las instrucciones son las mismas en todas las conversaciones, y dentro de una conversación cada vuelta empieza con todo lo de la anterior.

**Ejemplo resuelto**, con las cuatro vueltas de la lección anterior y precios inventados. Un token leído de la caché cuesta el 20 % de uno normal, y guardarlo, el 120 %. El prefijo de 3000 tokens ya está en la caché:

- Se leen de la caché 3000 + 3100 + 3470 + 3840 = 13 410 tokens.
- Son nuevos 14 620 − 13 410 = 1210.
- Equivalen a 13 410 × 0,2 + 1210 × 1,2 = 4134 tokens normales.
- Coste: 4134 × 4 / 1 000 000 + 0,0096 de salida = **0,0261 €**, frente a 0,0681 €: un 62 % menos.

### La regla: lo fijo, delante

La coincidencia se busca desde el principio. En cuanto aparece un token distinto, lo que sigue ya no sirve.

```mermaid
flowchart TB
    subgraph BIEN["✅ <b>Orden que aprovecha la caché</b>"]
        direction LR
        B1["🔧 <b>Herramientas</b><br/>iguales para todos"] --> B2["📜 <b>Instrucciones</b><br/>iguales para todos"] --> B3["💬 <b>Historial</b><br/>crece por el final"] --> B4["🕰️ <b>Hora y datos<br/>del momento</b>"]
    end
    subgraph MAL["⚠️ <b>Orden que la rompe</b>"]
        direction LR
        M1["🕰️ <b>Hora actual</b><br/>cambia cada vez"] --> M2["🔧 <b>Herramientas</b><br/>se procesan otra vez"] --> M3["📜 <b>Instrucciones</b><br/>se procesan otra vez"] --> M4["💬 <b>Historial</b><br/>se procesa otra vez"]
    end
    class B1,B2,B3 accion
    class B4 dato
    class M1 aviso
    class M2,M3,M4 proceso
```

```nodos
BIEN:
  concepto: cache-de-prefijo
MAL:
  titulo: Un solo dato variable al principio
  texto: El contenido es el mismo, pero ninguna petición empieza igual que otra. Se paga todo entero.
B1:
  titulo: Herramientas
  texto: Siempre en el mismo orden. Generarlas desde un conjunto sin orden fijo cambia el prefijo sin que nadie lo note.
B2:
  titulo: Instrucciones
  texto: Sin el nombre del cliente ni la fecha. Lo que depende de la conversación va después.
B3:
  titulo: Historial
  texto: Solo se añade al final. Reescribir o resumir mensajes antiguos invalida la caché desde ese punto.
B4:
  titulo: Datos del momento
  texto: Van al final, donde no afectan a lo anterior.
M1:
  titulo: Hora actual al principio
  texto: Cambia en cada petición, así que no hay comienzo común.
M2:
  titulo: Herramientas detrás de la hora
  texto: Son idénticas, pero ya no están en un prefijo idéntico.
M3:
  titulo: Instrucciones detrás de la hora
  texto: Les pasa lo mismo que a las herramientas.
M4:
  titulo: Historial detrás de la hora
  texto: Cada vuelta vuelve a procesar toda la conversación.
```

Lo hemos medido con un modelo real, `qwen3:1.7b` en Ollama, y unas normas de unos 950 tokens. Con las normas delante y la hora detrás, la segunda petición leyó 947 de sus 973 tokens de la caché y procesó la entrada en 0,8 segundos. Con la hora delante, leyó 12 y tardó 9,2 segundos. La salida completa está en la práctica.

### Lo que hay que comprobar

Cada proveedor tiene sus condiciones. En la API de Anthropic, consultada el 2027-01-02: el orden es herramientas, instrucciones y mensajes; cambiar la definición de una herramienta invalida todo; la entrada dura 5 minutos desde el último uso, ampliables a una hora pagando más; y por debajo de un tamaño mínimo no se guarda nada **y no se devuelve ningún error**. Por eso la prueba fiable es mirar los tokens leídos de la caché en la respuesta: `cache_read_input_tokens` en Anthropic o `prompt_eval_cached_count` en Ollama.

Guardar cuesta más que no usar la caché. Si el prefijo no se reutiliza, pierdes dinero: en la práctica, poner la hora al principio con la caché activada sale a 0,0797 €, más que los 0,0680 € de no usarla.

## Menos contexto

La caché abarata lo repetido, pero lo repetido sigue ocupando la ventana del modelo. El módulo 14 explica cómo recortar. Desde el punto de vista del coste, lo más rentable es:

- **Acortar lo que devuelven las herramientas.** Un resultado de 2000 tokens en la primera vuelta se relee en todas las siguientes.
- **Quitar herramientas que no se usan.** Sus definiciones van en cada petición.
- **Dar vueltas de menos.** Una herramienta que devuelve el pedido y la política aplicable ahorra una llamada entera al modelo.

Recortar y usar la caché chocan: resumir el historial en cada vuelta cambia el prefijo y lo invalida. Resume pocas veces, al llegar a un umbral, y no poco a poco.

## Elegir modelo

| Estrategia | Cómo funciona | Cuándo encaja | Cuándo no, y qué hacer |
|---|---|---|---|
| **Un solo modelo** | El más barato que pasa la puerta de calidad | Tareas parecidas entre sí | Si las fáciles son muchas y las difíciles, caras de fallar: enruta |
| **Enrutado** | Se clasifica la petición y se elige modelo | Las categorías se distinguen bien desde el principio | Si el clasificador se equivoca a menudo: un solo modelo |
| **Cascada** | Prueba el barato y pasa al caro si el resultado no convence | Hay una comprobación fiable y barata del resultado | Si no puedes comprobarlo o ya se ha escrito algo: enruta antes de actuar |

Anthropic pone el enrutado a modelos más pequeños para las preguntas fáciles como ejemplo de este patrón. La cascada la estudiaron Chen, Zaharia y Zou en FrugalGPT (2023), con ahorros grandes en sus conjuntos de datos. Son resultados suyos, sobre tareas de una sola respuesta: mide los tuyos.

En un agente, la cascada tiene un peligro: si el modelo barato ya ha creado la devolución, no se puede «probar otra vez» con el caro.

**El resultado de la práctica no es el que se espera.** Enrutar cuesta 0,0122 € por ejecución, menos de la mitad que el modelo grande. Pero el clasificador se equivoca a veces y el pequeño falla algo más, así que se resuelve un punto menos de tareas. Con 3 € por fallo, el coste total por tarea resuelta **sube** de 0,167 a 0,186 €. Con enrutado, el gasto total (modelo y fallos) solo bajaría si cada fallo costara menos de 1,40 €. Ese punto de equilibrio es la cuenta que hay que hacer, con tus números, antes de decidir.

## Error típico: medir la caché en el laboratorio

En las pruebas, las peticiones van seguidas y la caché acierta siempre. En producción, de madrugada pasa media hora entre consultas y cada una paga la escritura. Vigila la proporción de tokens leídos de la caché como una métrica más, por horas.

## Puntos clave

- Orden de prueba: caché, menos contexto y, por último, modelo. Evalúa después de cada cambio.
- La caché de prefijo exige un comienzo idéntico: herramientas e instrucciones delante, lo variable al final.
- Comprueba los aciertos en la respuesta del proveedor. Puede no guardar nada sin avisar.
- Escribir en la caché sin reutilizarla sale más caro que no usarla.
- Enrutar ahorra modelo y puede añadir fallos. Calcula a partir de qué coste por fallo deja de compensar.

## Referencias

- Anthropic, [Prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching) (consultado el 2027-01-02).
- Ollama, [Usage](https://docs.ollama.com/api/usage), con `prompt_eval_cached_count` (consultado el 2027-01-02).
- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), patrón de enrutado.
- L. Chen, M. Zaharia y J. Zou, [FrugalGPT](https://arxiv.org/abs/2305.05176), 2023.
