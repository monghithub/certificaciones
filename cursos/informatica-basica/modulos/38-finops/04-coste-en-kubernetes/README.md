# El coste en Kubernetes

## Objetivos de aprendizaje

- **4.1** Explicar por qué la factura de la nube no basta con Kubernetes.
- **4.2** Describir qué mide OpenCost y qué necesita.
- **4.3** Distinguir peticiones, uso y capacidad ociosa.
- **4.4** Consultar el coste por *namespace*.

## Por qué no basta la factura

La factura cobra **nodos**; los equipos usan **pods**. Varios equipos comparten el mismo nodo, y parte queda sin usar. Hay que repartir el coste de cada nodo entre los pods según lo que reservan y consumen.

**Ejemplo.** Un nodo cuesta 100 € al mes y, para simplificar, solo contamos CPU. Tiene 4 CPU. El equipo A reserva 2 y el B reserva 1. A le corresponden 50 €, a B 25 € y quedan **25 € ociosos**, que alguien tiene que asumir o eliminar.

| Concepto | Qué es |
|---|---|
| Petición (*request*) | Lo que el pod reserva |
| Uso | Lo que consume de verdad |
| Ocioso (*idle*) | Lo que se paga y nadie reserva |

Si el uso es mucho menor que la petición, hay margen para ajustar.

## OpenCost

[OpenCost](https://www.opencost.io/) es un proyecto abierto (Apache 2.0) y neutral para **medir y asignar** costes de infraestructura y contenedores. Nació en Kubecost, entró en la CNCF en junio de 2022 y está en fase de **incubación** desde octubre de 2024.

Necesita Kubernetes 1.21 o superior y **Prometheus**, donde guarda las métricas.

```mermaid
flowchart LR
    K["<b>Kubernetes</b><br/>pods y nodos"]
    P["<b>Prometheus</b><br/>métricas"]
    PR["<b>Precios</b>"]
    O["<b>OpenCost</b>"]
    A["<b>API e interfaz</b><br/>coste por namespace"]
    K --> P
    P --> O
    PR --> O
    O --> A
    class K servicio
    class P componente
    class PR dato
    class O componente
    class A servicio
    class O foco
```

```nodos
K:
  titulo: Clúster
  texto: Aporta peticiones, uso y nodos.
P:
  titulo: Prometheus
  texto: Requisito de OpenCost. Recoge y guarda las métricas.
PR:
  titulo: Precios
  texto: Los del proveedor de nube o unos propios en un centro de datos.
O:
  concepto: opencost
A:
  titulo: Resultado
  texto: Consultable por API, con kubectl cost o en la interfaz web.
```

## Consultar

```bash
kubectl port-forward --namespace opencost service/opencost 9003 9090
curl -G http://localhost:9003/allocation/compute -d window=60m -d aggregate=namespace
```

- `window`: periodo.
- `aggregate`: cómo agrupar.
- La interfaz está en `http://localhost:9090`.

| Necesidad | Herramienta |
|---|---|
| Coste por equipo en un clúster | OpenCost |
| Coste antes de desplegar | Infracost |
| Comparar facturas de varios proveedores | Datos en formato FOCUS |

## Puntos clave

- La factura cobra nodos; los equipos usan pods.
- El coste se reparte por peticiones y uso, y lo ocioso se mide aparte.
- OpenCost es abierto, neutral y de la CNCF (incubación); necesita Prometheus.
- La API `/allocation` agrupa por *namespace* en una ventana de tiempo.

## Referencias

- OpenCost, [instalación](https://www.opencost.io/docs/installation/install), [API](https://www.opencost.io/docs/integrations/api) y [kubectl cost](https://www.opencost.io/docs/integrations/kubectl-cost).
- CNCF, [OpenCost](https://www.cncf.io/projects/opencost/).

## Práctica: OpenCost en un clúster local

**Objetivo:** montar un clúster en contenedores con kind, instalar Prometheus y OpenCost y medir el coste por *namespace*.

> Los comandos parten de la documentación oficial (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si algo ha cambiado, forma parte de la práctica.

Necesitas Docker, kind, kubectl y Helm.

### 1. Instalar

`instalar.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
kind create cluster --name finops
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo add opencost-charts https://opencost.github.io/opencost-helm-chart
helm repo update
helm install prometheus prometheus-community/prometheus --namespace prometheus-system --create-namespace
helm install opencost opencost-charts/opencost --namespace opencost --create-namespace
kubectl rollout status --namespace opencost deployment/opencost
```

Si OpenCost no encuentra Prometheus, indica su servicio en un `values.yaml` según la documentación del *chart* y actualiza con `-f values.yaml`.

### 2. Crear carga

```bash
kubectl create namespace equipo-a
kubectl create deployment web --image=nginx --replicas=3 --namespace equipo-a
kubectl set resources deployment web --requests=cpu=200m,memory=128Mi --namespace equipo-a
```

Espera unos minutos para que haya métricas.

### 3. Consultar

```bash
kubectl port-forward --namespace opencost service/opencost 9003 9090 &
curl -G http://localhost:9003/allocation/compute -d window=60m -d aggregate=namespace
```

### 4. Qué observar

1. ¿Cuánto cuesta `equipo-a`? ¿Y lo ocioso?
2. Duplica las peticiones de CPU sin que cambie el uso: ¿qué pasa con el coste?
3. ¿Qué precios usa, si no hay nube?

### 5. Limpieza

```bash
kind delete cluster --name finops
```

**Solución orientativa:** el coste sube con las peticiones aunque el uso no cambie, porque reservan capacidad. En un clúster local los precios son los que trae OpenCost por defecto o los que configures.
