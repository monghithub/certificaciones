# Pods y Deployments

## Objetivos de aprendizaje

- **2.1** Explicar qué es un pod y por qué no se crean pods sueltos.
- **2.2** Usar etiquetas y selectores para relacionar objetos.
- **2.3** Escribir un Deployment y escalarlo.
- **2.4** Actualizar de forma progresiva y volver atrás.

## El pod

Un **pod** es la unidad mínima de Kubernetes: **uno o varios contenedores** que comparten la misma IP y pueden compartir volúmenes, y que siempre se ejecutan juntos en el mismo nodo. Lo habitual es **un contenedor por pod**; varios solo cuando están muy acoplados (por ejemplo, un *sidecar* que recoge los registros de la aplicación).

Los pods son **efímeros**: si su nodo cae, no se «mueven», se pierden. Por eso casi nunca se crean pods sueltos, sino con un controlador que los vuelva a crear: un **Deployment** para aplicaciones sin estado.

## Etiquetas y selectores

Las **etiquetas** son pares clave-valor que se ponen a los objetos (`app: web`). Los **selectores** eligen objetos por sus etiquetas. Así se relacionan sin referencias directas:

- El Deployment gestiona los pods que coinciden con su `selector`.
- El Service envía tráfico a los pods que coinciden con el suyo.

## Un Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: tienda
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web            # gestiona los pods con esta etiqueta…
  template:
    metadata:
      labels:
        app: web          # …y los crea con ella
    spec:
      containers:
        - name: web
          image: nginx:1.27-alpine
          ports:
            - containerPort: 80
```

El `selector` y las etiquetas de la `template` **deben coincidir**. El Deployment no crea los pods directamente: crea un **ReplicaSet**, que mantiene el número de réplicas. Por eso los pods tienen nombres como `web-56547b957b-gzxg7`: Deployment, ReplicaSet (un *hash* de la plantilla) y un sufijo aleatorio.

```mermaid
flowchart LR
    D["<b>Deployment web</b><br/>replicas: 3"]
    RS["<b>ReplicaSet</b><br/>web-56547b957b"]
    subgraph PODS["<b>Pods con app: web</b>"]
        P1["<b>web-56547b957b-gzxg7</b>"]
        P2["<b>web-56547b957b-…</b>"]
        P3["<b>web-56547b957b-…</b>"]
    end
    D -->|"crea"| RS
    RS -->|"mantiene 3"| P1
    RS --> P2
    RS --> P3
    class D proceso
    class RS componente
    class P1,P2,P3 servicio
    class RS foco
```

```nodos
D:
  concepto: deployment
RS:
  concepto: replicaset
PODS:
  concepto: etiqueta-k8s
P1:
  titulo: Un pod
  texto: Su nombre une el del Deployment, el hash de la plantilla del ReplicaSet y un sufijo aleatorio.
P2:
  concepto: pod
P3:
  titulo: Pod de reemplazo
  texto: Si un pod falla o se borra, el ReplicaSet crea otro para volver a 3.
```

```bash
kubectl apply -f web.yaml
kubectl -n tienda rollout status deploy/web
kubectl -n tienda get pods
kubectl -n tienda scale deploy/web --replicas=5   # (mejor, cambiar replicas en el manifiesto)
```

## Actualizaciones progresivas

Al cambiar la plantilla (por ejemplo, la imagen), el Deployment crea un **ReplicaSet nuevo** y va sustituyendo pods poco a poco. La estrategia por defecto es `RollingUpdate`, con `maxSurge: 25%` (pods de más que puede haber durante la actualización) y `maxUnavailable: 25%` (pods que pueden faltar).

```bash
kubectl -n tienda set image deploy/web web=nginx:1.28-alpine
kubectl -n tienda rollout status deploy/web
```

Qué pasa si la versión nueva está rota, comprobado con una imagen inexistente (`nginx:no-existe`): el pod nuevo se queda en `ImagePullBackOff` y **los tres pods de la versión anterior siguen en marcha**. La actualización se detiene y el servicio no se corta. Para volver atrás:

```bash
kubectl -n tienda rollout undo deploy/web
```

`rollout undo` recupera la plantilla anterior, pero **no** cambia el manifiesto: kubectl avisa de que la anotación de la última configuración aplicada queda desactualizada. Lo recomendable es corregir el manifiesto en Git y volver a aplicarlo.

## Puntos clave

- Un pod agrupa contenedores que comparten IP y se ejecutan juntos; lo normal es uno por pod.
- Los pods son efímeros: se gestionan con controladores como Deployment.
- Las etiquetas y los selectores relacionan Deployments, pods y Services.
- Un Deployment crea un ReplicaSet que mantiene las réplicas.
- La actualización progresiva sustituye pods poco a poco; si la versión nueva falla, la anterior sigue sirviendo.
- `rollout undo` vuelve atrás, pero el manifiesto en Git debe reflejar el estado final.

## Referencias

- Kubernetes, [Pods](https://kubernetes.io/docs/concepts/workloads/pods/).
- Kubernetes, [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/).
- Kubernetes, [Labels and Selectors](https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/).
