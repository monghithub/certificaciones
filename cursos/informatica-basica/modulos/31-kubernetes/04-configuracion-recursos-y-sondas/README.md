# Configuración, recursos y sondas

## Objetivos de aprendizaje

- **4.1** Inyectar configuración con ConfigMaps y datos sensibles con Secrets.
- **4.2** Entender los límites de seguridad de los Secrets.
- **4.3** Fijar requests y limits, y reconocer un OOMKilled.
- **4.4** Configurar sondas de disponibilidad, de vida y de arranque.
- **4.5** Organizar recursos con namespaces.

## ConfigMap y Secret

La imagen es la misma en todos los entornos; lo que cambia se inyecta con:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: web-config
  namespace: tienda
data:
  MENSAJE: "Hola desde Kubernetes"
---
apiVersion: v1
kind: Secret
metadata:
  name: web-secreto
  namespace: tienda
type: Opaque
stringData:
  CLAVE_API: "no-la-subas-a-git"
```

En el contenedor, se cargan como variables de entorno (también se pueden montar como ficheros):

```yaml
envFrom:
  - configMapRef:
      name: web-config
  - secretRef:
      name: web-secreto
```

## Lo que un Secret no es

Los valores de un Secret se guardan en **base64**, que es una **codificación, no un cifrado**: `kubectl get secret web-secreto -o jsonpath='{.data.CLAVE_API}'` devuelve `bm8tbGEtc3ViYXMtYS1naXQ=`, y `base64 -d` lo descifra sin clave. Según la documentación de Kubernetes, por defecto los Secrets se guardan **sin cifrar en etcd**, y cualquiera que pueda crear pods en un namespace puede leer sus Secrets.

| Medida | Para qué |
|---|---|
| Cifrado en reposo de etcd | Que una copia de etcd no exponga los Secrets |
| RBAC restrictivo | Limitar quién puede leer Secrets o crear pods |
| No guardar Secrets en Git en claro | Usar herramientas como Sealed Secrets o SOPS, o un gestor externo de secretos |

## Recursos: requests y limits

```yaml
resources:
  requests:
    cpu: 50m        # 0,05 CPU
    memory: 32Mi
  limits:
    memory: 64Mi
```

- Los **requests** son lo que el contenedor pide. El **planificador** los usa para elegir un nodo con hueco.
- Los **limits** son el máximo. Si un contenedor supera su límite de **memoria**, el núcleo lo mata: aparece como **`OOMKilled`**. Comprobado con un pod limitado a 64 MiB que intentaba reservar 200 MiB. Si supera el límite de **CPU**, no muere: se le **frena** (*throttling*).

Sin requests, el planificador no sabe cuánto ocupa cada pod y puede saturar un nodo; sin límite de memoria, un pod con una fuga puede afectar a todo el nodo.

## Sondas

El kubelet comprueba la salud de los contenedores con tres tipos de **sonda**:

| Sonda | Pregunta | Si falla |
|---|---|---|
| `readinessProbe` (disponibilidad) | ¿Puede atender tráfico ahora? | Se saca del Service; **no** se reinicia |
| `livenessProbe` (vida) | ¿Sigue vivo o se ha bloqueado? | Se **reinicia** el contenedor |
| `startupProbe` (arranque) | ¿Ha terminado de arrancar? | Mientras no pase, las otras dos no se evalúan |

```yaml
readinessProbe:
  httpGet:
    path: /
    port: 80
  periodSeconds: 5
livenessProbe:
  httpGet:
    path: /
    port: 80
  periodSeconds: 10
```

Un error habitual es usar como sonda de vida algo que depende de otros servicios (la base de datos): si la base de datos cae, Kubernetes reinicia todos los pods sin necesidad, lo que no arregla nada. La sonda de vida debe comprobar **solo el propio proceso**.

## Namespaces

Un **namespace** agrupa recursos (`tienda`, `pagos`, `staging`). Los nombres son únicos dentro de cada uno, y sobre ellos se aplican permisos (RBAC) y cuotas. No aíslan la red por sí solos: para eso están las *NetworkPolicies*.

## Puntos clave

- ConfigMap para configuración, Secret para datos sensibles; se inyectan como variables o ficheros.
- base64 no es cifrado: los Secrets van sin cifrar en etcd salvo que se configure el cifrado en reposo.
- Requests para planificar; limits como máximo. Superar el límite de memoria da OOMKilled; el de CPU, *throttling*.
- La sonda de disponibilidad saca del tráfico; la de vida reinicia; la de arranque protege los arranques lentos.
- La sonda de vida no debe depender de otros servicios.
- Los namespaces organizan y permiten aplicar permisos y cuotas.

## Referencias

- Kubernetes, [ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/) y [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/).
- Kubernetes, [Good practices for Kubernetes Secrets](https://kubernetes.io/docs/concepts/security/secrets-good-practices/).
- Kubernetes, [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/).
- Kubernetes, [Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/).
- Kubernetes, [Namespaces](https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/).
