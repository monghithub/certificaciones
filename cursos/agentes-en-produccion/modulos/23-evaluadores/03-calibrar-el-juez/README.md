# Calibrar el juez

## Objetivos de aprendizaje

- **2.3.3** Calibrar un juez comparándolo con etiquetas humanas.

## Qué significa calibrar

**Calibrar** un juez es comprobar cuánto coincide con personas que conocen el dominio, ajustar la rúbrica y volver a medir hasta que los errores que quedan sean aceptables. Existe porque el juez es un instrumento de medida: antes de fiarte de una báscula, pesas algo cuyo peso conoces.

El procedimiento:

1. **Elige una muestra** de respuestas reales que incluya bastantes malas. Si todas son buenas, no sabrás si el juez detecta las malas.
2. **Etiquétala con dos personas**, por separado y con la misma rúbrica que usará el juez. Si no coinciden entre ellas, el problema está en la rúbrica.
3. **Divide la muestra en dos:** una parte para ajustar y otra para comprobar.
4. **Pasa el juez**, mira los desacuerdos de la primera parte y corrige la rúbrica.
5. **Informa con la segunda parte**, que no se ha usado para ajustar.

```mermaid
flowchart LR
    M["💬 <b>Muestra</b><br/>buenas y malas"] --> H["👥 <b>Etiquetas humanas</b><br/>dos personas"]
    H --> A["🛠️ <b>Parte de ajuste</b>"]
    H --> C["🔒 <b>Parte de comprobación</b>"]
    A --> R["✏️ <b>Rúbrica</b><br/>se corrige"]
    R --> J["⚖️ <b>Juez</b>"]
    J -->|leer los desacuerdos| A
    J -->|una vez ajustado| K["📊 <b>Kappa y errores</b><br/>por clase y longitud"]
    C --> K
    K --> D{"🚦 <b>¿Vale para<br/>decidir?</b>"}
    class M,H dato
    class A accion
    class C aviso
    class R proceso
    class J ia
    class K dato
    class D decision
```

```nodos
M:
  titulo: Muestra de respuestas
  texto: Añade malas a propósito si escasean y apúntalo. La proporción de la muestra no será la de producción.
H:
  titulo: Etiquetas humanas
  texto: Son la referencia, y también se equivocan. Por eso se mide primero el acuerdo entre las dos personas.
A:
  titulo: Parte de ajuste
  texto: Se leen los desacuerdos uno a uno para saber si falla el juez, la rúbrica o la etiqueta.
C:
  concepto: conjunto-reservado
R:
  concepto: rubrica
J:
  concepto: modelo-juez
K:
  concepto: kappa-de-cohen
D:
  titulo: Decisión de uso
  texto: Depende del daño de cada error, no solo de una cifra.
  seccion: 23-evaluadores/03-calibrar-el-juez#qué-hacer-con-el-resultado
```

## Por qué el acuerdo simple engaña

El **acuerdo observado** es la proporción de respuestas en las que persona y juez coinciden. Parece suficiente y no lo es. Imagina cien respuestas de las que 95 son buenas y un «juez» que lo aprueba todo sin leer. Coincide con la persona en 95 de 100: un 95 % de acuerdo y ninguna utilidad.

La **kappa de Cohen** descuenta el acuerdo que se obtendría por azar si cada uno repartiera sus veredictos con las proporciones que tiene:

> κ = (acuerdo observado − acuerdo esperado) / (1 − acuerdo esperado)

Vale 1 si coinciden en todo, 0 si coinciden lo que cabría esperar por azar y es negativa si coinciden menos.

## Ejemplo resuelto

Una persona y un juez califican las mismas 100 respuestas:

| | Juez: correcta | Juez: incorrecta | Total persona |
|---|---|---|---|
| **Persona: correcta** | 40 | 5 | 45 |
| **Persona: incorrecta** | 10 | 45 | 55 |
| **Total juez** | 50 | 50 | 100 |

1. **Acuerdo observado:** coinciden en 40 + 45 = 85 de 100, es decir, 0,85.
2. **Acuerdo esperado:** la persona dice «correcta» el 45 % de las veces y el juez, el 50 %. Por azar coincidirían en «correcta» 0,45 × 0,50 = 0,225 y en «incorrecta» 0,55 × 0,50 = 0,275. En total, 0,50.
3. **Kappa:** (0,85 − 0,50) / (1 − 0,50) = 0,35 / 0,50 = **0,70**.

Con el juez que lo aprueba todo, el observado es 0,95 y el esperado, 0,95 × 1 + 0,05 × 0 = 0,95. Kappa es 0 / 0,05 = **0**. Es lo que buscábamos: una medida que no premia la pereza.

## Mira los errores, no solo kappa

Los 15 desacuerdos no son iguales. El juez aprueba 10 de las 55 respuestas malas (18 %) y suspende 5 de las 45 buenas (11 %). Si el juez protege de información falsa a los clientes, el 18 % es el número importante.

Después, separa los errores por lo que sospeches que influye. En la práctica, un juez simulado con sesgo de longitud aprueba 21 de 31 malas cortas y **25 de 25 malas largas**. El acuerdo global, 76 %, no lo habría contado. Tras ajustarlo con otra muestra, aprueba 1 de 31 y 2 de 25, y kappa pasa de 0,23 a 0,88. Es un ejemplo construido: en la simulación el sesgo es lineal y se puede restar. Con un juez real se trabaja sobre la rúbrica, los ejemplos, el modelo o la longitud permitida, y la mejora suele ser menor.

## Límites de kappa

- **No hay un umbral universal.** Existen escalas que llaman «buena» o «excelente» a cada tramo; son convenciones. Una referencia más útil es la kappa entre tus dos personas: pedir al juez mucho más que eso no tiene sentido.
- **Depende de las proporciones.** Si casi todas las respuestas son buenas, unos pocos desacuerdos hunden kappa. Dala junto con la tabla completa.
- **Necesita muestra.** Con seis respuestas, un solo desacuerdo la cambia por completo.
- **Hay alternativas.** Thakur y otros prefieren la pi de Scott, que calcula el azar con las proporciones conjuntas de los dos evaluadores. Si ambos reparten igual sus veredictos, las dos medidas coinciden.

## Qué hacer con el resultado

| Resultado de la comprobación | Decisión |
|---|---|
| Las personas no coinciden entre sí | Reescribir la rúbrica; todavía no hay nada que automatizar |
| El juez coincide con ellas casi tanto como ellas entre sí | Usarlo, con una revisión humana periódica de una muestra |
| Falla sobre todo en un tipo de respuesta | Enviar ese tipo a una persona y usar el juez en el resto |
| Aprueba muchas malas | No usarlo para bloquear cambios; probar otro modelo o volver a código y personas |
| El criterio afecta a dinero o a derechos | Aunque sea bueno, la decisión final es de una persona |

Vuelve a calibrar cuando cambien el modelo del juez, la rúbrica o el tipo de respuestas. Un cambio de juez a mitad de una serie rompe la comparación: la tasa puede subir porque el juez nuevo es más blando.

## El error típico

**Ajustar e informar con las mismas etiquetas.** Después de corregir la rúbrica diez veces mirando los mismos cincuenta desacuerdos, el acuerdo sobre esos cincuenta es optimista. Es el problema de los casos reservados, aplicado al juez. Guarda la segunda parte y úsala al final.

## Puntos clave

- Calibrar es comparar con etiquetas humanas, ajustar y comprobar con otra muestra.
- Mide antes el acuerdo entre dos personas: marca lo que se puede pedir.
- El acuerdo simple premia a quien lo aprueba todo; kappa lo descuenta.
- κ = (observado − esperado) / (1 − esperado). En el ejemplo, 0,70.
- Separa las malas aprobadas de las buenas suspendidas, y por longitud.
- Vuelve a calibrar si cambian el juez, la rúbrica o las respuestas.

## Referencias

- Thakur y otros, [Judging the Judges](https://arxiv.org/abs/2406.12624), 2024: kappa de Cohen, pi de Scott y por qué no basta el porcentaje de acuerdo.
- Zheng y otros, [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685), 2023: acuerdo entre jueces y personas.
- En «Informática Básica»: [evaluar bien](/c/informatica-basica/modulo/47-machine-learning/04-evaluar-bien), con la matriz de confusión.
