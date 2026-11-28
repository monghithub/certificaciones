# Estrategia de negocio

Este módulo desarrolla la cuarta sección, alrededor del **15 %** del examen: cómo se elige, implanta, mide y protege una solución, y cómo se hace de forma responsable.

## Objetivos de aprendizaje

- **Task 4.1.** Describir los pasos para implantar una solución transformadora.
- **Task 4.2.** Definir la IA segura y su importancia.
- **Task 4.3.** Describir la importancia de la IA responsable.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 4.1.1 | Tipos de soluciones | [Tipos de soluciones](#tipos-de-soluciones) |
| 4.1.2 | Factores que influyen | [Necesidades y recursos](#necesidades-y-recursos) |
| 4.1.3 | Elegir la solución | [Elegir la solución](#elegir-la-solución) |
| 4.1.4 | Pasos para integrarla | [Integrar la IA generativa](#integrar-la-ia-generativa) |
| 4.1.5 | Medir el impacto | [Medir el impacto](#medir-el-impacto) |
| 4.2.1 | Seguridad en el ciclo de vida | [Seguridad en el ciclo de vida](#seguridad-en-el-ciclo-de-vida) |
| 4.2.2 | SAIF | [SAIF](#saif) |
| 4.2.3 | Herramientas de seguridad | [Herramientas de seguridad](#herramientas-de-seguridad) |
| 4.3.1 | IA responsable y transparencia | [IA responsable](#ia-responsable) |
| 4.3.2 | Privacidad | [Privacidad](#privacidad) |
| 4.3.3 | Calidad, sesgo y equidad | [Calidad, sesgo y equidad](#calidad-sesgo-y-equidad) |
| 4.3.4 | Responsabilidad y explicabilidad | [Responsabilidad y explicabilidad](#responsabilidad-y-explicabilidad) |

## Teoría

### Tarea 4.1: implantar

#### Tipos de soluciones

Generación de texto, de imágenes y de código, y experiencias personalizadas. Se elige por el problema, no por la moda.

#### Necesidades y recursos

| Necesidad | Pregunta |
|---|---|
| Escala | ¿Cuántos usuarios? |
| Personalización | ¿Cómo de especializada? |
| Interacción | ¿Cómo se usará? |
| Privacidad | ¿Qué sensibilidad tienen los datos? |
| Latencia | ¿Qué tiempo de respuesta se admite? |
| Conectividad | ¿Hay conexión siempre? |

Y los recursos: **personas**, **dinero** y **tiempo**.

#### Elegir la solución

| Situación | Solución |
|---|---|
| Productividad diaria en Workspace | Gemini para Google Workspace |
| Encontrar información interna | Gemini Enterprise |
| Atención a clientes | La suite de experiencia del cliente |
| Aplicación propia con control | Agent Platform |
| Sin conexión, en el dispositivo | Modelos en el borde (Gemini Nano) |

#### Integrar la IA generativa

```mermaid
flowchart LR
    V["🎯 <b>Visión</b>"] --> P["📋 <b>Priorizar casos</b>"]
    P --> C["🛠️ <b>Invertir en capacidades</b>"]
    C --> G["🤝 <b>Gestionar el cambio</b>"]
    G --> M["📊 <b>Medir el valor</b>"]
    M -.-> P
    class V decision
    class P,C,G proceso
    class M accion
```

```nodos
V:
  titulo: Visión
  texto: La dirección fija el rumbo (de arriba abajo).
P:
  titulo: Priorizar casos
  texto: Los empleados proponen usos prácticos (de abajo arriba) y se eligen los de valor claro.
C:
  titulo: Invertir en capacidades
  texto: Datos, herramientas y talento.
G:
  titulo: Gestionar el cambio
  texto: Formación, comunicación y acompañamiento.
M:
  titulo: Medir el valor
  texto: Se compara con los objetivos y se mejora de forma continua.
```

Una buena estrategia combina **de arriba abajo** y **de abajo arriba**, con enfoque, exploración, responsabilidad, recursos, medición y mejora continua.

#### Medir el impacto

Se fija una **línea base** antes de empezar y se compara después: tiempo ahorrado, coste por caso, satisfacción, ingresos o errores.

**Ejemplo.** Resolver una consulta costaba 4 € y ahora 2,50 €. Con 20 000 consultas al mes, el ahorro es de 1,50 × 20 000 = 30 000 €. Si la solución cuesta 12 000 € al mes, el beneficio neto es de 18 000 €.

### Tarea 4.2: IA segura

#### Seguridad en el ciclo de vida

| Etapa | Riesgo | Protección |
|---|---|---|
| Datos | Manipulación o fuga | Control de acceso, procedencia |
| Entrenamiento | Envenenamiento | Validación y trazabilidad |
| Despliegue | Robo del modelo, abuso | Identidad, límites |
| Uso | Inyección de instrucciones | Filtros y vigilancia |

**IA segura** protege el sistema de ataques y mal uso. **IA responsable** procura que no cause daño y se use con ética. Se complementan.

#### SAIF

El **Secure AI Framework** de Google ayuda a gestionar los riesgos de seguridad de la IA. Sus seis elementos:

1. Ampliar las bases de seguridad al ecosistema de IA.
2. Extender la detección y la respuesta a las amenazas de IA.
3. Automatizar las defensas.
4. Armonizar los controles de las plataformas.
5. Adaptar los controles con ciclos de respuesta rápidos.
6. Poner los riesgos en el contexto de los procesos de negocio.

#### Herramientas de seguridad

| Necesidad | Herramienta |
|---|---|
| Controlar quién accede a qué | IAM |
| Ver el estado de seguridad | Security Command Center |
| Vigilar lo que se ejecuta | Herramientas de supervisión de cargas |
| Partir de una base segura | Infraestructura segura desde el diseño |

### Tarea 4.3: IA responsable

#### IA responsable

Se considera en **todo** el ciclo, desde los datos hasta la supervisión. La **transparencia** permite saber que hay una IA, para qué y con qué límites. Los principios de IA de Google se agrupan en innovación audaz, desarrollo y despliegue responsables y progreso colaborativo.

#### Privacidad

- **Anonimizar**: eliminar la identidad de forma que no se pueda recuperar.
- **Seudonimizar**: sustituirla por un identificador. Con información adicional **se puede revertir**.
- Riesgos: datos personales en los *prompts*, en los registros o en los datos de entrenamiento.

#### Calidad, sesgo y equidad

Datos poco representativos llevan a un modelo sesgado y a un trato desigual. Se revisan los datos, se evalúa por grupos y se vigila en producción.

#### Responsabilidad y explicabilidad

- **Responsabilidad** (*accountability*): hay personas que responden del sistema.
- **Explicabilidad**: se puede entender por qué dio un resultado.

## Puntos clave para el examen

- Combina estrategia de arriba abajo y de abajo arriba.
- Mide con una línea base.
- IA segura protege de ataques; IA responsable evita daños.
- SAIF tiene seis elementos.
- IAM controla el acceso; Security Command Center da visibilidad.
- Seudonimizar se puede revertir; anonimizar, no.
- La IA responsable abarca todo el ciclo.

## Referencias

- Google Cloud, [guía del examen](https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf).
- Google Cloud, [guía de estudio](https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf).
- Google Cloud, [página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader).
- Google, [SAIF](https://safety.google/intl/en/safety/saif/) y [principios de IA](https://ai.google/principles/).
