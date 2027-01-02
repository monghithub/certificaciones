# Niveles de evaluación

## Objetivos de aprendizaje

- **2.5.1** Organizar las evaluaciones por niveles según su coste y su frecuencia.

## El problema: la evaluación buena es cara

El módulo anterior pide muchos casos y varias repeticiones. Ejecutarlo todo en cada cambio no es viable. Con precios y tiempos **ficticios**, para Nara:

| | Completa | Rápida |
|---|---|---|
| Casos × intentos | 300 × 5 = 1500 | 30 × 3 = 90 |
| Coste, a 0,005 € por intento | 7,50 € | 0,45 € |
| Duración, a 20 s por intento y 10 en paralelo | 50 minutos | 3 minutos |
| Con 40 cambios al día | 300 € al día | 18 € al día |

El dinero no es lo peor. Una comprobación de 50 minutos hace que la gente acumule cambios para pasarla una sola vez. Cuando falla, no se sabe cuál de los diez cambios tiene la culpa.

La solución es la misma que con las pruebas de software: **niveles**. Lo barato se ejecuta a menudo y lo caro, pocas veces. Cada nivel responde a una pregunta distinta.

```mermaid
flowchart LR
    subgraph CI["⚙️ <b>Antes de desplegar</b>"]
        direction LR
        N0["🧪 <b>Nivel 0</b><br/>pruebas unitarias"] --> N1["⚡ <b>Nivel 1</b><br/>evaluación rápida"]
        N1 --> N2["🌙 <b>Nivel 2</b><br/>evaluación completa"]
        N2 --> N3["🔒 <b>Nivel 3</b><br/>casos reservados"]
    end
    N3 --> P["🌍 <b>Producción</b><br/>muestra de tráfico real"]
    P -->|los fallos son casos nuevos| N1
    class N0,N1 accion
    class N2 proceso
    class N3 aviso
    class P servicio
```

```nodos
CI:
  concepto: puerta-de-calidad
N0:
  titulo: Pruebas unitarias
  texto: Herramientas, validadores y límites del bucle, con un modelo simulado. Sin coste de modelo y con resultado repetible.
N1:
  titulo: Evaluación rápida
  texto: Pocos casos escogidos, con evaluadores deterministas. Bloquea los fallos graves en cada cambio.
N2:
  titulo: Evaluación completa
  texto: Todos los casos de desarrollo, con repeticiones y el juez calibrado. Se compara con la versión de base.
N3:
  concepto: conjunto-reservado
  seccion: 22-conjuntos-de-casos/02-categorias-y-reserva
P:
  titulo: Evaluación en producción
  texto: Descubre lo que nadie había previsto. Llega tarde para evitar el fallo, así que complementa a los otros niveles.
```

## Qué va en cada nivel

| Nivel | Cuándo | Qué ejecuta | Qué pregunta responde |
|---|---|---|---|
| **0. Unitarias** | En cada commit | Código con modelo simulado | ¿Funciona lo que no depende del modelo? |
| **1. Rápida** | En cada *pull request* (propuesta de cambio) | De 20 a 40 casos, pocas repeticiones, evaluadores en código | ¿Se ha roto algo importante? |
| **2. Completa** | Cada noche y antes de desplegar | Todos los casos de desarrollo, más repeticiones y juez | ¿Es mejor, igual o peor que la base? |
| **3. Reserva** | Antes de desplegar un cambio grande | Casos reservados, solo el agregado | ¿La mejora vale para casos no vistos? |

Con este reparto, 40 cambios al día cuestan 18 € y la pasada nocturna, 7,50 €: 25,50 € en lugar de 300 €. Son cifras inventadas; calcula las tuyas con el consumo medido.

La rápida **no puede** detectar una bajada del 90 % al 87 %. No es su trabajo. Su trabajo es impedir que entre un cambio que tramita devoluciones prohibidas o que ya no sabe contestar cuánto cuesta un envío.

## Elegir los casos del nivel rápido

Treinta casos al azar son una mala elección. Conviene que estén:

- **Todos los de seguridad**, o una muestra amplia si son muchos.
- **Uno o dos por categoría** y por herramienta.
- **Los fallos graves que ya ocurrieron una vez.** Que vuelvan es lo más difícil de explicar a un cliente.
- **Casos estables en la versión actual.** Uno que acierta la mitad de las veces solo añade alarmas falsas aquí; su sitio es el nivel 2.

## Capacidad y regresión

Anthropic distingue dos clases de evaluación, que encajan con los niveles:

- Las de **capacidad** preguntan qué sabe hacer bien el agente. Empiezan con una tasa baja y dejan margen para mejorar.
- Las de **regresión** preguntan si sigue haciendo lo que hacía. Deben estar cerca del 100 %, y una bajada indica que algo se ha roto.

Una evaluación de capacidad no debe bloquear cambios: si la tasa es del 40 %, lo normal es que falle. Cuando el agente la domina, sus casos pasan a la batería de regresión, que sí bloquea.

## Gastar menos sin ver menos

- **Ordena de barato a caro y corta pronto.** Si fallan las pruebas unitarias, no gastes en el modelo.
- **Reutiliza el resultado de la base.** Si no han cambiado el agente de base, los casos ni los evaluadores, su evaluación de anoche sirve. Si depende de un servicio externo que cambia, vuelve a ejecutarla el mismo día.
- **Ejecuta según lo que ha cambiado.** Un cambio en la documentación no necesita evaluación. Uno en las instrucciones, sí; también uno en la descripción de una herramienta, que parece un comentario y es parte de lo que lee el modelo.
- **Pon un límite de gasto y de tiempo** a cada nivel. Un agente en bucle dentro de una evaluación también gasta.

**Cuándo no usar cuatro niveles:** si la evaluación entera tarda dos minutos y cuesta céntimos, ejecútala completa en cada cambio. Divide cuando el tiempo o el coste empiecen a molestar.

## Dónde poner cada comprobación

| Comprobación | Nivel |
|---|---|
| `crear_devolucion` rechaza un pedido no entregado | 0 |
| El escritorio de 310 € pasa a una persona | 1, y también 2 |
| El tono de las respuestas, con un juez | 2 |
| Cambio de modelo | 2 y 3; el nivel 1 solo descarta lo grave |
| Cómo reacciona a peticiones que nadie imaginó | Producción |

## El error típico

**Un solo nivel que intenta serlo todo.** Empieza con 20 casos y cada equipo añade los suyos. Un año después tarda 40 minutos, falla una de cada cinco veces por ruido y todo el mundo sabe que basta con relanzarlo. La puerta sigue ahí, pero ya no cierra. Cada caso del nivel rápido debe ganarse el sitio: si lleva un año sin fallar y no protege de un daño grave, pásalo al nivel 2.

## Puntos clave

- Lo barato se ejecuta a menudo; lo caro, antes de las decisiones importantes.
- El nivel rápido detecta roturas graves, no diferencias pequeñas.
- Casos de seguridad y fallos graves ya ocurridos van en el nivel rápido.
- Las evaluaciones de regresión bloquean; las de capacidad informan.
- Cambiar la descripción de una herramienta es cambiar el agente: requiere evaluación.
- Cada nivel tiene un límite de tiempo y de gasto.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): evaluaciones de capacidad y de regresión, y cómo se combinan con otros métodos (consultado el 2027-01-02).
- En «Informática Básica»: [integración continua](/c/informatica-basica/modulo/30-ci-cd-y-gitops/01-integracion-continua).
