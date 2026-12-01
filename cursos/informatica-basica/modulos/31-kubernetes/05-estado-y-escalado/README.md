# Estado y escalado

## Objetivos de aprendizaje

- **5.1** Pedir almacenamiento persistente con PersistentVolumeClaims.
- **5.2** Elegir entre Deployment y StatefulSet.
- **5.3** Escalar automáticamente con el HorizontalPodAutoscaler.
- **5.4** Diagnosticar problemas habituales con kubectl.

## Almacenamiento persistente

Los volúmenes normales de un pod viven y mueren con él. Para datos que deben sobrevivir, un pod pide almacenamiento con una **PersistentVolumeClaim** (PVC):

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: datos-bd
spec:
  accessModes: ["ReadWriteOnce"]
  resources:
    requests:
      storage: 10Gi
```

Kubernetes la vincula a un **PersistentVolume** (PV). En la nube, una **StorageClass** crea el disco automáticamente (aprovisionamiento dinámico). El pod monta la PVC sin saber qué disco hay detrás.

## Deployment o StatefulSet

| | Deployment | StatefulSet |
|---|---|---|
| Para | Aplicaciones sin estado (APIs, webs) | Aplicaciones con estado (bases de datos, colas) |
| Nombre de los pods | Aleatorio (`web-56547b957b-gzxg7`) | Estable y ordenado (`bd-0`, `bd-1`) |
| Almacenamiento | Compartido o ninguno | Una PVC **propia por pod** (`volumeClaimTemplates`) |
| Orden | Todos a la vez | Arranque y parada en orden |

Que exista StatefulSet no significa que haya que llevar todas las bases de datos a Kubernetes: un servicio gestionado del proveedor de nube suele ser más sencillo de operar.

## Escalado automático

El **HorizontalPodAutoscaler** (HPA) ajusta el número de réplicas de un Deployment según una métrica:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: web
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: web
  minReplicas: 2
  maxReplicas: 10
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
```

Dos condiciones para que funcione: el clúster necesita un servidor de métricas (como *metrics-server*), y los contenedores deben declarar **requests** de CPU, porque la utilización se calcula como porcentaje de lo pedido. Si un HPA gestiona las réplicas, conviene quitar `replicas` del manifiesto del Deployment, para que `kubectl apply` no las reinicie.

## Diagnóstico con kubectl

| Síntoma | Qué mirar |
|---|---|
| Pod en `Pending` | `kubectl describe pod`: eventos del planificador (no hay recursos, PVC sin vincular) |
| `ImagePullBackOff` | Nombre o etiqueta de la imagen, credenciales del registro |
| `CrashLoopBackOff` | `kubectl logs pod --previous`: la salida del contenedor que falló |
| `OOMKilled` | Límite de memoria demasiado bajo o fuga de memoria |
| El Service no responde | `kubectl get endpointslices`: ¿coincide el selector? ¿hay pods listos? |

`kubectl describe` y `kubectl get events` cuentan casi siempre qué ha pasado.

## Puntos clave

- Los datos persistentes van en PersistentVolumeClaims, que se vinculan a PersistentVolumes, a menudo creados por una StorageClass.
- Deployment para aplicaciones sin estado; StatefulSet para las que necesitan identidad y almacenamiento propios.
- El HPA escala según métricas; necesita un servidor de métricas y requests de CPU.
- Pending, ImagePullBackOff, CrashLoopBackOff y OOMKilled se diagnostican con describe, logs y events.

## Referencias

- Kubernetes, [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/).
- Kubernetes, [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/).
- Kubernetes, [Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/).
