# Qué es Kubernetes y cómo está hecho

## Objetivos de aprendizaje

- **1.1** Explicar qué problema resuelve un orquestador de contenedores.
- **1.2** Describir el modelo de estado deseado y los bucles de control.
- **1.3** Identificar los componentes del plano de control y de los nodos.
- **1.4** Trabajar con manifiestos de forma declarativa.

## Por qué hace falta un orquestador

Docker ejecuta contenedores en **una** máquina. En producción hay que ejecutar muchos contenedores en **varias** máquinas y resolver preguntas que Docker no responde:

- ¿En qué máquina se ejecuta cada contenedor, según los recursos libres?
- ¿Quién vuelve a arrancar un contenedor que se cae, o los de una máquina que se apaga?
- ¿Cómo se actualiza una versión sin cortar el servicio?
- ¿Cómo se encuentran los servicios entre sí si sus contenedores cambian de máquina e IP?

**Kubernetes** (abreviado **K8s**: la K, ocho letras y la s) responde a todo eso. Google lo liberó como código abierto en 2014, a partir de su experiencia ejecutando cargas de producción; su nombre viene del griego «timonel».

## Estado deseado y bucles de control

La idea central es **declarativa**: no le dices a Kubernetes «arranca tres contenedores», sino «quiero que haya tres réplicas de esto». Lo escribes en un **manifiesto** YAML y lo envías al clúster:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  # … plantilla del pod …
```

A partir de ahí, unos **controladores** comparan sin parar el **estado real** con el **deseado** y actúan para acercarlos. Es un **bucle de control**, como un termostato: si hay dos réplicas y quieres tres, crea una; si un nodo cae y se pierden pods, los vuelve a crear en otro. Al preparar esta lección, se borró a mano un pod de un Deployment de tres réplicas y, en segundos, apareció otro con un nombre nuevo.

## Arquitectura

```mermaid
flowchart LR
    subgraph CP["<b>Plano de control</b>"]
        API["<b>kube-apiserver</b><br/>única puerta de entrada"]
        ETCD["<b>etcd</b><br/>estado del clúster"]
        SCH["<b>kube-scheduler</b><br/>elige nodo"]
        CM["<b>controller-manager</b><br/>bucles de control"]
    end
    subgraph N1["<b>Nodo</b>"]
        KL["<b>kubelet</b><br/>arranca y vigila pods"]
        KP["<b>kube-proxy</b><br/>reglas de red de los Services"]
        RT["<b>containerd</b><br/>runtime de contenedores"]
    end
    U["<b>kubectl</b>"] --> API
    API <--> ETCD
    SCH --> API
    CM --> API
    KL --> API
    KL --> RT
    class API,SCH,CM proceso
    class ETCD dato
    class KL,KP,RT componente
    class U actor
    class API foco
```

```nodos
CP:
  titulo: Plano de control
  texto: Toma las decisiones globales del clúster (qué se ejecuta y dónde) y guarda su estado.
API:
  titulo: kube-apiserver
  texto: Expone la API de Kubernetes. Todos los componentes y kubectl hablan con ella; es el único que habla con etcd.
ETCD:
  concepto: etcd
SCH:
  titulo: kube-scheduler
  texto: Asigna cada pod nuevo a un nodo, teniendo en cuenta los recursos pedidos y las restricciones.
CM:
  concepto: estado-deseado
  titulo: kube-controller-manager
N1:
  titulo: Nodo
  texto: Máquina (física o virtual) donde se ejecutan los pods.
KL:
  concepto: kubelet
KP:
  titulo: kube-proxy
  texto: Mantiene en cada nodo las reglas de red que hacen funcionar los Services.
RT:
  titulo: Runtime de contenedores
  texto: Ejecuta los contenedores. Kubernetes usa runtimes compatibles con CRI, como containerd; las imágenes construidas con Docker funcionan porque siguen el estándar OCI.
U:
  concepto: kubectl
```

| Componente | Dónde | Función |
|---|---|---|
| `kube-apiserver` | Plano de control | La API: única puerta de entrada al clúster |
| `etcd` | Plano de control | Base de datos clave-valor con todo el estado |
| `kube-scheduler` | Plano de control | Decide en qué nodo va cada pod |
| `kube-controller-manager` | Plano de control | Ejecuta los bucles de control (réplicas, nodos…) |
| `kubelet` | Cada nodo | Arranca los contenedores de los pods del nodo y vigila su salud |
| `kube-proxy` | Cada nodo | Reglas de red para los Services |
| Runtime (containerd) | Cada nodo | Ejecuta los contenedores |

## Trabajar de forma declarativa

| Comando | Estilo | Comentario |
|---|---|---|
| `kubectl apply -f web.yaml` | Declarativo | Recomendado: el manifiesto, versionado en Git, es la fuente de verdad |
| `kubectl create deployment …`, `kubectl scale …` | Imperativo | Útil para probar; los cambios no quedan en ningún fichero |

Si cambias el clúster a mano y luego aplicas el manifiesto, el manifiesto gana y tu cambio se pierde. Llevar los manifiestos a Git y aplicar desde ahí (lo que se llama **GitOps**) hace los cambios revisables y repetibles.

Para practicar en local hay herramientas como **kind**, que crea un clúster dentro de contenedores Docker. Es la que se usó para comprobar los ejemplos de este tema (Kubernetes 1.37).

## Puntos clave

- Kubernetes orquesta contenedores en varias máquinas: planifica, reinicia, actualiza y conecta.
- Se declara el estado deseado; los controladores reconcilian continuamente el estado real.
- El plano de control (API, etcd, planificador y controladores) decide; los nodos (kubelet, kube-proxy, runtime) ejecutan.
- Todo pasa por el kube-apiserver; etcd guarda el estado.
- Trabaja de forma declarativa con `kubectl apply` y manifiestos en Git.

## Referencias

- Kubernetes, [Overview](https://kubernetes.io/docs/concepts/overview/).
- Kubernetes, [Components](https://kubernetes.io/docs/concepts/overview/components/).
- Kubernetes, [Controllers](https://kubernetes.io/docs/concepts/architecture/controller/).
- [kind](https://kind.sigs.k8s.io/).
