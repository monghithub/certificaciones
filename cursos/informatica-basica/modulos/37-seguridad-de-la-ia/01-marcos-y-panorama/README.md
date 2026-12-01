# Marcos y panorama

## Objetivos de aprendizaje

- **1.1** Explicar qué cambia en seguridad cuando una aplicación usa un LLM.
- **1.2** Situar los marcos de OWASP, MITRE ATLAS y NIST AI RMF.
- **1.3** Reconocer las categorías del OWASP Top 10 para LLM de 2026.
- **1.4** Reconocer las categorías del OWASP Top 10 para aplicaciones con agentes.

> **Los marcos de referencia**
>
> | Marco | Qué problema resuelve | Idea en una línea |
> |---|---|---|
> | [OWASP para LLM](#owasp-top-10-para-llm) | Qué vulnerabilidades revisar en una aplicación con LLM | Lista de diez riesgos, edición 2026 |
> | [OWASP para agentes](#owasp-top-10-para-agentes) | Qué añaden los agentes autónomos | Lista de diez riesgos, edición 2026 |
> | [MITRE ATLAS](#mitre-atlas) | Cómo actúan los atacantes | Tácticas y técnicas contra sistemas de IA |
> | [NIST AI RMF](#nist-ai-rmf) | Cómo gestionar el riesgo en la organización | Cuatro funciones |

## Qué cambia con un LLM

En una aplicación clásica, el código y los datos viajan por canales distintos: una consulta parametrizada separa la orden SQL del valor. En un LLM, **instrucciones y datos comparten el mismo canal**, el texto, y el modelo no los distingue de forma fiable. Además:

- La salida es **probabilística**: la misma entrada puede dar respuestas distintas.
- El modelo puede **actuar** a través de herramientas.
- Parte de la lógica está en **datos que no escribiste** (el modelo, los documentos recuperados).

La seguridad clásica sigue haciendo falta: un LLM es un componente más, y se suma a los riesgos de la aplicación web que lo rodea.

## OWASP Top 10 para LLM

La edición **2026** (consultada el 2026-11-28) enumera:

| Código | Riesgo | En pocas palabras |
|---|---|---|
| LLM01 | *Prompt Injection* | La entrada cambia el comportamiento del modelo |
| LLM02 | *Sensitive Information Disclosure* | Se filtra información confidencial |
| LLM03 | *Excessive Agency* | El sistema puede hacer más de lo necesario |
| LLM04 | *Supply Chain* | Modelos, datos o dependencias comprometidos |
| LLM05 | *Data and Model Poisoning* | Datos o modelos manipulados |
| LLM06 | *Unbounded Consumption* | Consumo sin límite de recursos y dinero |
| LLM07 | *Misinformation* | Respuestas incorrectas que parecen ciertas |
| LLM08 | *Hidden Context Exposure* | Se extrae el contexto oculto, como las instrucciones del sistema |
| LLM09 | *Vector and Embedding Weaknesses* | Fallos en el almacén de vectores y la recuperación |
| LLM10 | *Improper Output Handling* | La salida se usa sin validar |

> La lista cambia entre ediciones: en la de 2025, la agencia excesiva y el consumo sin límite ocupaban otros puestos, y *System Prompt Leakage* era una categoría. Comprueba siempre la edición que citas.

## OWASP Top 10 para agentes

Los agentes encadenan decisiones y usan herramientas, con memoria y a veces con otros agentes. OWASP publica una lista propia, también de **2026**:

| Código | Riesgo |
|---|---|
| ASI01 | *Agent Goal Hijack*: desviar el objetivo del agente |
| ASI02 | *Tool Misuse and Exploitation*: usar mal herramientas legítimas |
| ASI03 | *Identity and Privilege Abuse*: abusar de su identidad y permisos |
| ASI04 | *Agentic Supply Chain Vulnerabilities*: componentes comprometidos |
| ASI05 | *Unexpected Code Execution*: ejecución de código no prevista |
| ASI06 | *Memory & Context Poisoning*: envenenar su memoria |
| ASI07 | *Insecure Inter-Agent Communication*: comunicación insegura entre agentes |
| ASI08 | *Cascading Failures*: fallos que se propagan |
| ASI09 | *Human-Agent Trust Exploitation*: explotar la confianza de las personas |
| ASI10 | *Rogue Agents*: agentes que se desvían de lo previsto |

## MITRE ATLAS

**ATLAS** (*Adversarial Threat Landscape for AI Systems*) es una base de conocimiento pública de tácticas y técnicas de ataque contra sistemas de IA. La versión 2026.11 tiene 16 tácticas, entre ellas el acceso al modelo, el reconocimiento, la exfiltración y el impacto. Sirve para describir un ataque con un vocabulario común y buscar qué defensas faltan.

## NIST AI RMF

El marco de gestión del riesgo de IA del NIST organiza el trabajo en cuatro funciones. Está en proceso de revisión.

```mermaid
flowchart LR
    subgraph G["<b>Govern</b><br/>cultura, políticas y responsabilidades"]
        MA["<b>Map</b><br/>contexto y riesgos"]
        ME["<b>Measure</b><br/>analizar y medir"]
        MN["<b>Manage</b><br/>priorizar y responder"]
    end
    MA --> ME
    ME --> MN
    MN -.-> MA
    class G capa
    class MA,ME,MN proceso
    class MA foco
```

```nodos
G:
  titulo: Govern
  texto: Función transversal que crea la cultura, las políticas y las responsabilidades, y alimenta a las otras tres.
MA:
  titulo: Map
  texto: Establece el contexto del sistema y encuadra sus riesgos.
ME:
  titulo: Measure
  texto: Analiza, evalúa y vigila el riesgo con métodos cuantitativos y cualitativos.
MN:
  titulo: Manage
  texto: Dedica recursos a los riesgos según su prioridad y planifica la respuesta.
```

El NIST publicó además un perfil para IA generativa (NIST AI 600-1, julio de 2024).

| Necesidad | Marco |
|---|---|
| Revisar una aplicación con LLM | OWASP para LLM |
| Revisar un agente con herramientas | OWASP para agentes |
| Describir un ataque o planear un ejercicio de ataque | MITRE ATLAS |
| Organizar la gestión del riesgo en la empresa | NIST AI RMF |

## Puntos clave

- En un LLM, instrucciones y datos comparten canal: es la raíz de la inyección.
- La seguridad clásica sigue haciendo falta.
- OWASP tiene listas de 2026 para LLM y para agentes; cita siempre la edición.
- ATLAS describe tácticas y técnicas; NIST AI RMF, la gestión del riesgo.
- Las funciones de NIST AI RMF son Govern, Map, Measure y Manage.

## Referencias

- OWASP, [Top 10 para aplicaciones con LLM 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) y [para aplicaciones con agentes 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/).
- MITRE, [datos de ATLAS](https://github.com/mitre-atlas/atlas-data).
- NIST, [núcleo del AI RMF](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) y [página del marco](https://www.nist.gov/itl/ai-risk-management-framework).
