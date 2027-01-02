# Degradar el servicio sin caerse

## Objetivos de aprendizaje

- **3.3.2** Degradar el servicio con interruptores, alternativas y límites.

## Cuando reintentar no basta

Los reintentos sirven para un fallo de un segundo. Si el proveedor del modelo está caído veinte minutos, cada petición gasta todos sus intentos, hace esperar al cliente y termina fallando. Mientras tanto, la cola crece y añade tráfico a un servicio que intenta recuperarse.

Hacen falta tres piezas: dejar de llamar (**interruptor**), ofrecer algo menos en su lugar (**degradación controlada**) y no aceptar más de lo que se puede atender (**límites**).

## El interruptor

Un **interruptor** (*circuit breaker*) vigila los resultados de las llamadas a un servicio:

```mermaid
flowchart LR
    C["🟢 <b>Cerrado</b><br/>las llamadas pasan"] -->|"fallan demasiadas"| A["🔴 <b>Abierto</b><br/>rechaza al instante"]
    A -->|"pasa la pausa"| S["🟡 <b>Semiabierto</b><br/>deja pasar una prueba"]
    S -->|"la prueba va bien"| C
    S -->|"la prueba falla"| A
    A -.->|"mientras tanto"| R["🪂 <b>Alternativa</b><br/>modelo de reserva o persona"]
    class C accion
    class A aviso
    class S decision
    class R proceso
```

```nodos
C:
  titulo: Cerrado
  texto: Estado normal. Cuenta los fallos recientes y se abre si superan el umbral.
A:
  concepto: interruptor
  titulo: Abierto
S:
  titulo: Semiabierto
  texto: Una o pocas llamadas de prueba. Evita que todo el tráfico vuelva de golpe sobre un servicio que acaba de recuperarse.
R:
  concepto: degradacion
```

La práctica simula una caída de 90 segundos, con una petición cada 5 y un solo trabajador que las atiende:

| | Solo reintentos | Un solo intento | Interruptor |
|---|---|---|---|
| Llamadas al modelo principal | 46 | 40 | 23 |
| Respuestas de la alternativa | 3 | 8 | 21 |
| Espera máxima del cliente | 86 s | 57 s | 24 s |

Con reintentos, el trabajador se queda atascado y la cola crece. Quitarlos ayuda, pero cada petición sigue agotando los 10 segundos de su tiempo límite. Con el interruptor, a partir del tercer fallo los clientes reciben la alternativa enseguida.

Tres decisiones al configurarlo:

- **Uno por dependencia.** La documentación de resilience4j, una biblioteca de Java, avisa del error de compartir uno entre servicios: si falla uno, se corta el acceso a todos. En un agente, el modelo principal, el de reserva y cada herramienta externa llevan el suyo.
- **Qué cuenta como fallo.** Los errores transitorios y los tiempos agotados. Un «no existe el pedido» no: el servicio funciona.
- **Cuánto dura la pausa.** En la práctica son 30 segundos. Por eso la recuperación, en el segundo 110, no se nota hasta el 126. Más corta detecta antes; también molesta más al servicio caído.

Un fallo de **calidad** no abre este interruptor. Si el modelo responde rápido y mal, todas las llamadas son correctas para él. Eso lo detecta la evaluación en línea del módulo 35.

## Qué ofrecer en su lugar

La **degradación controlada** (*graceful degradation*) da un servicio reducido y útil. Para Nara:

| Falta | Nivel de servicio | Qué se pierde |
|---|---|---|
| El modelo principal | Modelo de reserva, ya evaluado con los mismos casos | Calidad en los casos difíciles |
| Los dos modelos | Flujo fijo: pide el número de pedido y muestra el estado | Conversación libre |
| El sistema de pedidos | Responde políticas; para lo demás, toma nota y avisa después | Datos del pedido |
| La pasarela de abonos | Registra la solicitud y dice que se tramitará | Abono inmediato |
| Todo | Traspaso a una persona o formulario | Autoservicio |

Cuatro condiciones para que funcione:

1. **Díselo al cliente.** «Ahora no puedo ver tu pedido, te escribimos en cuanto pueda» es correcto. Inventar el estado, no.
2. **Nunca relajes una comprobación de seguridad para seguir en marcha.** Si no se puede verificar el plazo de una devolución, no se aprueba por defecto.
3. **Evalúa la alternativa.** El modelo de reserva puede entender tus instrucciones de otra forma o pedir mal las herramientas. Necesita pasar la misma puerta de calidad, con sus propios umbrales.
4. **Úsala a menudo.** El libro de SRE recuerda que el código que no se ejecuta suele no funcionar. Manda un 1 % del tráfico a la reserva o ensaya la caída cada mes.

## Límites que protegen

Un agente puede saturar a los demás y a sí mismo. Cuatro límites lo evitan:

- **Ejecuciones simultáneas.** Por encima de un número, la petición espera o se rechaza con un mensaje claro. Aceptar sin límite convierte un pico en una caída.
- **Peticiones por cliente.** Uno solo no puede agotar la capacidad de todos.
- **Pasos y tokens por ejecución**, como en el módulo 12. Cortan el bucle que no avanza.
- **Gasto por hora o por día**, con aviso antes del corte. Un error en producción puede gastar en una noche el presupuesto de un mes.

Cuando hay que rechazar algo, conviene haber decidido antes **qué es prescindible**. El libro de SRE de Google, en el capítulo sobre sobrecarga, clasifica las peticiones por importancia y descarta primero las menos críticas. En Tienda Alameda, las devoluciones en curso van antes que las consultas generales, y los resúmenes internos se aplazan.

## Cómo elegir

| Situación | Técnica | Cuándo no, y qué hacer |
|---|---|---|
| Fallo suelto de un segundo | Reintento | Si dura minutos: interruptor |
| Dependencia caída durante minutos | Interruptor con alternativa | Si no hay alternativa útil: mensaje claro y cola |
| Más tráfico del que se puede atender | Límite de simultáneas y rechazo temprano | Si es un crecimiento estable: más capacidad |
| La operación puede causar daño si se hace a medias | Parar y avisar | Si solo es lectura: servicio reducido |

## Error típico: una reserva que cae con el principal

El modelo de reserva es del mismo proveedor, usa la misma cuenta y comparte el mismo límite de peticiones. El día que se alcanza el límite, fallan los dos. Revisa qué comparten: proveedor, región, credenciales, límite de uso y red. Si comparten todo, no es una reserva.

## Puntos clave

- El interruptor deja de llamar a un servicio que falla y prueba de vez en cuando si se ha recuperado. Uno por dependencia.
- Protege de la falta de respuesta, no de las malas respuestas.
- Define antes qué servicio reducido das cuando falta cada pieza, y díselo al cliente.
- Nunca se relaja una comprobación de seguridad para seguir funcionando.
- La alternativa se evalúa y se ejercita; si no, fallará el día que haga falta.
- Limita ejecuciones simultáneas, peticiones por cliente, pasos, tokens y gasto.

## Referencias

- Google SRE Book, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/), rechazo de carga y degradación.
- Google SRE Book, [Handling Overload](https://sre.google/sre-book/handling-overload/), importancia de las peticiones.
- resilience4j, [repositorio y guía de uso](https://github.com/resilience4j/resilience4j), estados del interruptor y uno por servicio.
- En «Informática Básica»: [Comunicación resiliente](/c/informatica-basica/modulo/14-microservicios/03-comunicacion-resiliente).
