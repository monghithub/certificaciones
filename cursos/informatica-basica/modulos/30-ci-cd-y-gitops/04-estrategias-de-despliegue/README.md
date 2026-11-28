# Estrategias de despliegue

## Objetivos de aprendizaje

- **4.1** Comparar despliegue progresivo, azul-verde y canario.
- **4.2** Separar el despliegue del lanzamiento con interruptores de funcionalidad.
- **4.3** Cambiar el esquema de la base de datos sin parar el servicio.
- **4.4** Decidir entre volver atrás y corregir hacia delante.

## Tres estrategias

| Estrategia | Cómo | Vuelta atrás | Coste |
|---|---|---|---|
| **Progresiva** (*rolling*) | Se sustituyen las instancias poco a poco | Otro despliegue progresivo | Bajo; es lo que hace un Deployment de Kubernetes |
| **Azul-verde** | Dos entornos completos; se despliega en el inactivo y se cambia el tráfico de golpe | Inmediata: volver a apuntar al anterior | El doble de recursos durante el cambio |
| **Canario** | La versión nueva recibe primero una pequeña parte del tráfico (el 5 %) y se amplía si sus métricas son buenas | Retirar el canario | Requiere enrutar por porcentaje y vigilar métricas |

El despliegue progresivo con sondas de disponibilidad y la vuelta atrás con `kubectl rollout undo` se practican en el tema de Kubernetes.

El **canario** encaja con las señales del tema de observabilidad: se compara la tasa de error y la latencia del canario con las de la versión estable y, si empeoran, se retira antes de que lo note la mayoría. Herramientas como Argo Rollouts o Flagger automatizan esa decisión.

## Desplegar no es lanzar

Un **interruptor de funcionalidad** (*feature flag*) es una condición configurable que activa o desactiva una funcionalidad **sin desplegar**:

```python
if flags.activo("pago-con-bizum", usuario):
    return pagar_con_bizum(pedido)
return pagar_con_tarjeta(pedido)
```

Así se separan dos decisiones:

- **Desplegar**: poner el código en producción, apagado. Es técnico y frecuente.
- **Lanzar**: activarlo, quizá solo para empleados, para el 10 % o para un país. Es de negocio y se puede revertir en segundos.

Permiten integrar a diario trabajo a medio hacer (desarrollo basado en el tronco). Su coste: cada interruptor es una rama más en el código. Fowler recomienda tratarlos como deuda y **eliminarlos** cuando la funcionalidad está lanzada del todo.

## La base de datos

Durante un despliegue progresivo o canario conviven **dos versiones** de la aplicación sobre **la misma base de datos**. Un cambio de esquema incompatible (renombrar una columna) rompe una de las dos. La técnica es **expandir y contraer** (*parallel change*), en varios despliegues:

1. **Expandir**: añadir la columna nueva, sin quitar la vieja.
2. Desplegar código que **escribe en las dos** y lee de la nueva; migrar los datos existentes.
3. Desplegar código que **solo usa la nueva**.
4. **Contraer**: borrar la columna vieja cuando ninguna versión la usa.

Cada paso es compatible con el anterior, así que cualquier despliegue se puede revertir.

## Volver atrás o corregir hacia delante

Ante un fallo en producción:

- **Volver atrás** (*rollback*): desplegar la versión anterior. Es lo más rápido **si** el cambio es reversible: por eso importa expandir y contraer.
- **Corregir hacia delante** (*roll forward*): desplegar una corrección. Con una tubería rápida y cambios pequeños, a veces es más sencillo.

Lo primero es **restaurar el servicio**; la causa se investiga después. Y en GitOps, la vuelta atrás se hace **revirtiendo el commit**, para que Git siga reflejando lo desplegado.

## Puntos clave

- Progresivo es lo básico; azul-verde da una vuelta atrás instantánea; canario limita el daño midiendo con poco tráfico.
- Los interruptores separan desplegar de lanzar; elimínalos cuando dejen de hacer falta.
- Cambios de esquema en varios pasos (expandir y contraer), porque conviven dos versiones.
- Primero restaurar el servicio: volver atrás si es reversible, o corregir hacia delante.

## Referencias

- Martin Fowler, [Blue Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html).
- Martin Fowler, [Canary Release](https://martinfowler.com/bliki/CanaryRelease.html).
- Pete Hodgson, [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html).
- Danilo Sato, [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html).
- Kubernetes, [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/).
