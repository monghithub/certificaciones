# Services y acceso

## Objetivos de aprendizaje

- **3.1** Explicar por qué hace falta un Service delante de los pods.
- **3.2** Elegir el tipo de Service: ClusterIP, NodePort o LoadBalancer.
- **3.3** Resolver un Service por DNS dentro del clúster.
- **3.4** Exponer aplicaciones HTTP con Ingress o la Gateway API.

## El problema: los pods cambian

Cada pod tiene su IP, pero los pods se crean y se destruyen continuamente (actualizaciones, fallos, escalado). Ningún cliente puede depender de esas IP. Un **Service** da un **nombre y una IP estables** a un grupo de pods, elegidos por etiquetas, y reparte el tráfico entre ellos:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
  namespace: tienda
spec:
  selector:
    app: web          # pods con esta etiqueta
  ports:
    - port: 80        # puerto del Service
      targetPort: 80  # puerto del contenedor
```

Kubernetes mantiene la lista de pods del Service en objetos **EndpointSlice**. Solo reciben tráfico los pods **listos** (los que pasan su sonda de disponibilidad; ver la lección siguiente).

```mermaid
flowchart LR
    CLI["<b>Pod cliente</b><br/>web.tienda.svc.cluster.local"]
    SVC["<b>Service web</b><br/>nombre e IP estables"]
    subgraph EPS["<b>EndpointSlice</b><br/>pods listos con app: web"]
        P1["<b>Pod</b><br/>listo"]
        P2["<b>Pod</b><br/>listo"]
    end
    P3["<b>Pod</b><br/>no pasa la sonda"]
    CLI -->|"puerto 80"| SVC
    SVC --> P1
    SVC --> P2
    SVC -.-x P3
    class CLI actor
    class SVC servicio
    class P1,P2 componente
    class P3 aviso
    class SVC foco
```

```nodos
CLI:
  titulo: Cliente dentro del clúster
  texto: Usa el nombre DNS del Service. Desde el mismo namespace basta con «web».
  seccion: 31-kubernetes/03-services-y-acceso#dns-interno
SVC:
  concepto: service
EPS:
  titulo: EndpointSlice
  texto: La lista de pods del Service, que Kubernetes mantiene al día mientras los pods se crean y se destruyen.
P1:
  concepto: pod
P2:
  titulo: Pod listo
  texto: Pasa su sonda de disponibilidad, así que recibe tráfico.
P3:
  concepto: sonda
```

## Tipos de Service

| Tipo | Accesible desde | Uso típico |
|---|---|---|
| `ClusterIP` (por defecto) | Solo dentro del clúster | Comunicación entre servicios internos |
| `NodePort` | Un puerto (30000–32767 por defecto) en cada nodo | Pruebas, entornos sin balanceador |
| `LoadBalancer` | Un balanceador externo que crea el proveedor de nube | Exponer un servicio a Internet en la nube |
| `ExternalName` | Alias DNS de un nombre externo | Apuntar a un servicio fuera del clúster |

## DNS interno

Cada Service recibe un nombre DNS con la forma `<servicio>.<namespace>.svc.cluster.local`. Desde un pod del mismo namespace basta con el nombre corto (`web`). Al preparar la lección, desde un pod temporal:

```bash
kubectl -n tienda run cliente --image=alpine:3.20 --restart=Never --rm -i -- \
  wget -qO- http://web.tienda.svc.cluster.local/
# devuelve la página de bienvenida de nginx, servida por uno de los pods
```

## Ingress y Gateway API

Para HTTP, tener un `LoadBalancer` por servicio es caro. Un **Ingress** define reglas por nombre de host y ruta hacia distintos Services detrás de un único punto de entrada:

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: tienda
  namespace: tienda
spec:
  rules:
    - host: tienda.example.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: web
                port:
                  number: 80
```

Un Ingress **no hace nada por sí solo**: necesita un **controlador de Ingress** instalado en el clúster (por ejemplo, el de NGINX o Traefik) que lea esas reglas y configure el proxy. La **Gateway API** es su sucesora, más expresiva y con roles separados (quien gestiona la infraestructura y quien define las rutas). El proyecto Kubernetes recomienda Gateway en lugar de Ingress: la API de Ingress está **congelada**, es decir, sigue disponible y estable y no hay planes de retirarla, pero ya no recibe cambios.

## Puntos clave

- Un Service da nombre e IP estables a un conjunto cambiante de pods, elegidos por etiquetas.
- Solo los pods listos reciben tráfico; la lista vive en EndpointSlices.
- ClusterIP es interno; NodePort abre un puerto en los nodos; LoadBalancer crea un balanceador externo.
- El DNS interno resuelve `<servicio>.<namespace>.svc.cluster.local`, o solo `<servicio>` en el mismo namespace.
- Ingress enruta HTTP por host y ruta y necesita un controlador; su API está congelada y se recomienda la Gateway API.

## Referencias

- Kubernetes, [Service](https://kubernetes.io/docs/concepts/services-networking/service/).
- Kubernetes, [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/).
- Kubernetes, [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/).
