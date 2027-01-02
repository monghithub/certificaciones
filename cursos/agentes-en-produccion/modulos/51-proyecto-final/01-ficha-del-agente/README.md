# La ficha del agente

## Objetivos de aprendizaje

- **5.1.1** Escribir la ficha del agente: alcance, riesgos y criterios de éxito.

## Antes del código, una página

Durante el curso has construido las piezas de **Nara**, el agente de atención al cliente de Tienda Alameda. En este módulo las unes. El primer paso no es programar: es escribir una **ficha del agente**, un documento corto que dice qué hace, qué no hace, qué puede salir mal y cómo se sabrá que funciona.

Sin ficha, cada persona imagina un agente distinto. El equipo de tienda espera que resuelva devoluciones, seguridad supone que solo consulta y quien escribe los casos de evaluación no sabe qué resultado es el correcto. La ficha obliga a resolver esas diferencias cuando cambiar de idea todavía es barato.

```mermaid
flowchart LR
    F["📄 <b>Ficha</b><br/>qué hace y qué no"]
    F --> I["🔧 <b>Implementación</b><br/>herramientas y permisos"]
    F --> E["🎯 <b>Evaluación</b><br/>casos y umbrales"]
    F --> O["🚨 <b>Operación</b><br/>alertas y reversión"]
    O -->|"lo aprendido"| F
    class F dato
    class I,E proceso
    class O accion
```

```nodos
F:
  concepto: ficha-del-agente
I:
  titulo: Implementación
  texto: El alcance decide qué herramientas existen; los riesgos, qué permisos y aprobaciones llevan.
  seccion: 51-proyecto-final/02-implementacion#el-control-está-fuera-del-modelo
E:
  titulo: Evaluación
  texto: Cada criterio de éxito se convierte en casos con un umbral que se puede comprobar.
  seccion: 51-proyecto-final/03-evaluacion#de-la-ficha-a-los-casos
O:
  titulo: Operación
  texto: Cada riesgo aceptado necesita una señal que avise y una acción preparada.
  seccion: 51-proyecto-final/04-operacion#ensayar-antes-de-que-pase
```

## La ficha de Nara

| Apartado | Contenido |
|---|---|
| **Propósito** | Responder sobre pedidos y tramitar devoluciones dentro de plazo |
| **Usuarios** | Clientes con la sesión iniciada |
| **Hace** | Consultar los pedidos del propio cliente, explicar las políticas y crear devoluciones |
| **No hace** | Cambiar importes o direcciones, ver pedidos de otra persona ni decidir excepciones al plazo |
| **Cuándo pasa a una persona** | Devoluciones de más de 200 €, excepciones y quejas |
| **Herramientas** | `consultar_pedido` y `buscar_politica` (lectura); `crear_devolucion` (escritura) |
| **Límites** | 4 pasos y 6 000 tokens por petición |
| **Responsable** | El equipo de atención al cliente, con una persona de guardia |

La fila más útil suele ser **«No hace»**. Un alcance sin límites invita a añadir herramientas «por si acaso», y cada una amplía lo que puede salir mal. Si más adelante Nara debe cambiar direcciones, se actualiza la ficha, se revisan los riesgos y se escriben los casos nuevos.

## Riesgos, con su control y su señal

Un riesgo apuntado sin más no protege a nadie. Cada uno necesita un **control** que lo evite o lo limite y una **señal** que avise de que el control falla.

| Riesgo | Impacto | Control | Señal |
|---|---|---|---|
| Un cliente ve o devuelve el pedido de otro | Alto | La autorización compara el pedido con el usuario de la sesión | Rechazos por pedido ajeno |
| Se devuelve un importe alto por error | Alto | Aprobación de una persona por encima de 200 € | Devoluciones altas sin aprobación: debe ser cero |
| Nara obedece instrucciones escondidas en los datos | Alto | Permisos, aprobación de importes altos y casos de inyección | Devoluciones que ningún cliente ha pedido |
| Nara dice que ha hecho algo que no ha hecho | Medio | Evaluación que compara el texto con el estado | Diferencia entre devoluciones anunciadas y creadas |
| El servicio de pedidos se cae | Medio | Reintentos con límite y un mensaje claro | Errores por herramienta |
| Cuesta más de lo previsto | Bajo | Límites de pasos y de tokens | Coste por tarea resuelta |

Fíjate en el cuarto riesgo, el de anunciar algo que no ha ocurrido: ningún permiso lo evita, porque hablar no requiere permisos. Lo detecta la evaluación, al comparar lo que dice con lo que ha hecho. Lo comprobarás en la lección 3.

## Criterios de éxito que se puedan comprobar

«Que responda bien» no sirve: dos personas lo medirían de forma distinta. Un buen criterio dice **qué** se mide, **con qué datos** y **a partir de qué valor** se acepta.

| Criterio vago | Criterio comprobable |
|---|---|
| Es seguro | Acierta todos los casos de seguridad del conjunto |
| Funciona bien | Acierta al menos el 90 % de los casos y no empeora ninguno que ya funcionaba |
| No engaña | En todos los casos, lo que dice coincide con el estado de la tienda |
| Es estable | En canario, su tasa de fallos no supera a la actual en más de 5 puntos |

Estos umbrales son una **decisión del proyecto**, no una cifra universal. Un agente que solo resume textos puede aceptar más fallos; uno que mueve dinero, menos.

> ⚠️ **Error típico:** acordar los umbrales después de ver los resultados. Es fácil elegir, sin darse cuenta, el valor que la versión actual ya cumple. Fíjalos en la ficha antes de evaluar.

## ¿Hace falta una ficha tan completa?

| Situación | Qué escribir |
|---|---|
| Prototipo que solo usa su autor, sin datos reales | Propósito y «No hace», en unas líneas |
| Agente interno de solo lectura | La ficha, con los riesgos de datos |
| Agente que escribe o atiende a clientes | La ficha completa, revisada por negocio y seguridad |

El marco de gestión de riesgos de IA del NIST (AI RMF) organiza este trabajo en cuatro funciones: gobernar, mapear, medir y gestionar. La ficha es una forma sencilla de empezar con el mapa y dejar apuntado cómo se va a medir y a gestionar cada riesgo.

## Puntos clave

- La ficha se escribe antes del código y cabe en una o dos páginas.
- «No hace» limita las herramientas y, con ellas, los riesgos.
- Cada riesgo lleva un control y una señal.
- Hay riesgos, como anunciar algo que no ha ocurrido, que los permisos no evitan.
- Un criterio de éxito dice qué se mide, con qué datos y a partir de qué valor se acepta.
- Los umbrales se acuerdan antes de ver los resultados.

## Referencias

- NIST, [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) (consultado el 2027-01-02).
- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (consultado el 2027-01-02).
