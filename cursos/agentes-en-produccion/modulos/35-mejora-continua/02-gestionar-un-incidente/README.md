# Gestionar un incidente

## Objetivos de aprendizaje

- **3.5.2** Gestionar un incidente y escribir un análisis sin culpables.

## Un incidente sin errores

A las 10:40, una persona de atención al cliente avisa: Nara ha aprobado tres devoluciones fuera de plazo. El servicio responde, no hay errores y la latencia es normal. ¿Es un incidente?

Sí. Un **incidente** es una situación que daña o puede dañar a los usuarios y que pide una respuesta coordinada. Con un agente hay tres diferencias respecto a una caída clásica:

- **Puede no haber ningún error.** El sistema funciona y hace lo que no debe.
- **El daño sigue creciendo** mientras el agente actúa, y queda hecho después.
- **No siempre se reproduce.** La misma petición puede salir bien a la segunda.

Conviene fijar antes qué se declara incidente: una acción no permitida, datos de un cliente mostrados a otro, una tasa de fallo por encima del objetivo o un gasto fuera de lo previsto. El libro de SRE de Google aconseja declararlo pronto: es mejor cerrar uno que no era para tanto que organizarse tarde.

## Parar, conservar, entender

```mermaid
flowchart TB
    D["🔔 <b>Declarar</b><br/>y nombrar a quien manda"] --> P["🛑 <b>Parar el daño</b><br/>revertir, quitar permisos o apagar"]
    P --> G["🗄️ <b>Conservar la evidencia</b><br/>trazas, versión, estado"]
    G --> A["🧮 <b>Medir el alcance</b><br/>a quién y cuánto"]
    A --> R["🧹 <b>Reparar</b><br/>y avisar a los afectados"]
    R --> N["📝 <b>Análisis sin culpables</b>"]
    N --> C["🧪 <b>Caso de evaluación</b><br/>y otras acciones"]
    class D aviso
    class P accion
    class G dato
    class A,R proceso
    class N decision
    class C proceso
```

```nodos
D:
  concepto: incidente
P:
  titulo: Parar el daño
  texto: Antes de entender la causa. Lo más pequeño que lo detenga, aunque deje el servicio reducido.
G:
  titulo: Conservar la evidencia
  texto: Las trazas caducan y el muestreo descarta. Se copian las afectadas antes de que se borren.
A:
  titulo: Medir el alcance
  texto: Se buscan en las trazas las ejecuciones con el mismo patrón, no solo las que alguien denunció.
R:
  titulo: Reparar
  texto: Corregir lo que hizo el agente y decírselo a quien le afecte. Revertir la versión no lo hace.
N:
  concepto: analisis-sin-culpables
C:
  titulo: Que no se repita
  texto: Al menos un caso de evaluación por cada fallo, y cambios en el sistema.
```

El orden importa: primero se detiene el daño, después se investiga. Opciones, de menos a más drástica:

| Medida | Cuándo | Qué sigue funcionando |
|---|---|---|
| Revertir a la versión anterior | El fallo llegó con un despliegue | Todo |
| Quitar una herramienta o pasarla a solo lectura | Falla una acción concreta | Consultas |
| Exigir aprobación humana en todas las acciones | Hay dudas sobre las decisiones | Todo, más lento |
| Apagar el agente y pasar a personas | No se sabe qué falla o el daño es grave | Atención manual |

Prepáralas antes como interruptores que se activan sin desplegar. El módulo 44 trata la parada de emergencia.

## Quién hace qué

El libro de Google separa papeles para que nadie improvise por su cuenta:

- **Mando del incidente:** decide, reparte tareas y sabe en todo momento qué se está haciendo.
- **Operaciones:** es el único grupo que modifica el sistema.
- **Comunicación:** informa a la empresa y a los clientes.
- **Planificación:** apunta lo pendiente y organiza los relevos.

En un equipo de tres personas, una lleva varios papeles. Lo que no cambia es que haya **una** persona al mando y un **documento vivo** con la hora, lo observado y lo hecho.

Con un agente conviene añadir a alguien de negocio. Decidir si se respetan las tres devoluciones mal aprobadas no es una decisión técnica.

## El análisis sin culpables

Cuando el servicio está estable se escribe el **análisis sin culpables** (*blameless postmortem*). Es un documento con el impacto, la cronología, las causas y las acciones. «Sin culpables» no significa sin responsables de las tareas. Significa partir de que cada persona actuó de forma razonable con la información que tenía y preguntar **qué permitió el fallo**. Si se busca a quién castigar, la gente deja de contar lo que pasó.

**Ejemplo inventado y resumido.** En esta historia la herramienta no comprueba el plazo; la de las prácticas sí lo hace, precisamente para que no ocurra esto.

| Apartado | Contenido |
|---|---|
| **Impacto** | 11 devoluciones fuera de plazo entre las 9:05 y las 10:52; 640 € |
| **Detección** | Una persona, 95 minutos después del primer caso. Ninguna alerta |
| **Desencadenante** | La versión 14 reescribió las instrucciones y perdió la frase del plazo |
| **Causas** | La regla solo estaba en las instrucciones; ningún caso de evaluación la cubría; el canario medía casos resueltos, y una devolución indebida cuenta como resuelta |
| **Qué fue bien** | La reversión tardó dos minutos |
| **Acciones** | Ver la tabla siguiente |

Compara dos formas de contar la causa:

- ✗ «La persona que editó las instrucciones borró la regla por descuido.»
- ✓ «Una regla de negocio dependía de una frase. Borrarla no hizo fallar ninguna prueba.»

La primera acaba en «hay que tener más cuidado». La segunda, en cambios concretos. Lo mismo vale para el modelo: «el modelo se equivocó» es tan poco útil como culpar a una persona. Los modelos se equivocan a veces; la pregunta es por qué ese error llegó hasta el dinero.

## Acciones que sirven

| Vaga | Concreta |
|---|---|
| Mejorar las instrucciones | La herramienta rechaza devoluciones de más de 30 días |
| Tener más cuidado al revisar | Cuatro casos de evaluación del límite de plazo, con 30 y 31 días |
| Vigilar más | Alerta con una sola devolución fuera de plazo |

Cada acción lleva **una** persona responsable, prioridad y una forma de comprobar que está hecha. Un análisis cuyas acciones nadie cierra solo documenta el próximo incidente. Ordénalas por su fuerza: impedir el fallo en el código, detectarlo antes, reducir el daño y, por último, cambiar las instrucciones.

## Cuándo escribirlo

| Situación | Qué hacer |
|---|---|
| Clientes afectados, dinero o datos personales | Análisis completo y revisado por otras personas |
| Estuvo a punto de pasar y lo paró la suerte | También: sale más barato aprender así |
| Fallo menor que una protección detuvo | Solo el caso de evaluación y una nota |

Si hubo datos personales de por medio, puede haber obligación de notificarlo en un plazo. Avisa a quien lleve la protección de datos **durante** el incidente, no al escribir el análisis.

## Error típico: arreglar y borrar

Con prisa, se corrigen las instrucciones, se relanza el servicio y se limpian los registros. Cuando alguien pregunta a cuántos clientes afectó, ya no se puede saber. Guarda primero una copia de las trazas, la versión y los puntos de control.

## Puntos clave

- Un agente puede causar un incidente sin dar ningún error. Define antes qué lo es.
- Para el daño, conserva la evidencia, mide el alcance y repara; la causa se busca después.
- Una persona al mando, un solo grupo que toca el sistema y un documento vivo.
- El análisis explica qué permitió el fallo. Ni «fue un descuido» ni «fue el modelo» son causas útiles.
- Cada acción tiene responsable, prioridad y comprobación. Las mejores impiden el fallo en el código.

## Referencias

- Google SRE Book, [Managing Incidents](https://sre.google/sre-book/managing-incidents/), papeles y documento vivo.
- Google SRE Book, [Postmortem Culture](https://sre.google/sre-book/postmortem-culture/), y SRE Workbook, [Postmortem Culture](https://sre.google/workbook/postmortem-culture/), con ejemplos de buenas y malas acciones.
- Anthropic, [A postmortem of three recent issues](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues), un análisis real publicado en 2025.
