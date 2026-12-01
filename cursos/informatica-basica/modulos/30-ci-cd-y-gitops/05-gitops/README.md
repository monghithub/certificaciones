# GitOps

## Objetivos de aprendizaje

- **5.1** Enunciar los cuatro principios de GitOps.
- **5.2** Comparar el despliegue por empuje con el modelo de GitOps.
- **5.3** Configurar una aplicación de Argo CD con sincronización automática.
- **5.4** Entender la reconciliación y la corrección de la deriva.

## Los cuatro principios

El proyecto OpenGitOps, de la CNCF, define GitOps con cuatro principios:

1. **Declarativo**: el estado deseado del sistema se expresa de forma declarativa (manifiestos, no órdenes).
2. **Versionado e inmutable**: se guarda de forma que conserva todo el historial de versiones (Git).
3. **Extraído automáticamente**: unos agentes **traen** el estado deseado de esa fuente.
4. **Reconciliado continuamente**: los agentes observan el estado real y tratan de aplicar el deseado.

## Empujar frente a extraer

| | Empuje (*push*) | GitOps (*pull*) |
|---|---|---|
| Quién aplica | La CI ejecuta `kubectl apply` | Un agente dentro del clúster |
| Credenciales del clúster | Las tiene la CI | Solo el agente; la CI no necesita acceso |
| Cambios manuales | Nadie los detecta | Se detectan y se pueden corregir |
| Auditoría y vuelta atrás | Depende de la CI | El historial de Git; volver atrás es revertir un commit |

Con GitOps, la CI **construye** la imagen y **actualiza el manifiesto** en Git (la nueva etiqueta o el nuevo digest); el agente hace el resto.

```mermaid
flowchart LR
    DEV["<b>Desarrollador</b>"]
    CI["<b>CI</b><br/>construye la imagen"]
    REG[("<b>Registro</b><br/>de imágenes")]
    GIT[("<b>Git</b><br/>manifiestos: estado deseado")]
    subgraph K8S["<b>Clúster</b>"]
        ARGO["<b>Argo CD</b><br/>agente"]
        APP["<b>Aplicación</b><br/>estado real"]
    end
    DEV -->|"push"| CI
    CI -->|"publica"| REG
    CI -->|"actualiza la etiqueta"| GIT
    ARGO -->|"extrae"| GIT
    ARGO -->|"reconcilia"| APP
    APP -.->|"descarga la imagen"| REG
    class DEV actor
    class CI proceso
    class REG,GIT dato
    class ARGO servicio
    class APP componente
    class GIT,ARGO foco
```

```nodos
DEV:
  titulo: Desarrollador
  texto: Nunca aplica cambios al clúster a mano. Volver atrás es revertir un commit.
CI:
  titulo: CI
  texto: Construye y publica la imagen y escribe la nueva etiqueta o digest en el manifiesto. No necesita credenciales del clúster.
REG:
  titulo: Registro
  texto: Guarda la imagen inmutable que se desplegará.
GIT:
  concepto: gitops
K8S:
  titulo: Clúster
  texto: Solo el agente que vive dentro tiene permisos para cambiarlo.
ARGO:
  concepto: argo-cd
APP:
  concepto: deriva
```

## Argo CD

**Argo CD** es un agente de GitOps para Kubernetes. Una `Application` dice qué repositorio y ruta se despliegan, y dónde:

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: guestbook
  namespace: argocd
spec:
  project: default
  source:
    repoURL: https://github.com/argoproj/argocd-example-apps.git
    targetRevision: HEAD
    path: guestbook
  destination:
    server: https://kubernetes.default.svc
    namespace: guestbook
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
    syncOptions:
      - CreateNamespace=true
```

Probado con **Argo CD 3.6.2** en un clúster kind de Kubernetes 1.37: a los pocos segundos de crearla, la aplicación estaba `Synced Healthy`, con el Deployment y el Service del repositorio desplegados y la revisión de Git anotada.

## Reconciliación y deriva

Con la aplicación sincronizada, se hicieron dos cambios **a mano**: escalar el Deployment a 3 réplicas y borrar el Service. Con `selfHeal: true`:

```text
cambios manuales: replicas=3, service borrado
restaurado en 1.2 s: replicas=1, service=1
   Service guestbook-ui Synced service/guestbook-ui created
   Deployment guestbook-ui Synced deployment.apps/guestbook-ui configured
```

Argo CD vigila el clúster y devolvió el estado de Git en poco más de un segundo. Después se desactivó `selfHeal` y se repitió el escalado:

```text
réplicas tras 20 s: 3
estado: OutOfSync Healthy
   Deployment guestbook-ui OutOfSync
```

La **deriva** (*drift*) se detecta y se muestra, pero no se corrige. Según la documentación, por defecto los cambios en el clúster no lanzan la sincronización automática; hace falta `selfHeal`.

Otros comportamientos por defecto que conviene conocer:

- **`prune`**: por seguridad, la sincronización automática **no borra** los recursos que desaparecen de Git, salvo con `prune: true`.
- **Consulta de Git**: Argo CD revisa el repositorio cada **120 s más hasta 60 s** aleatorios (unos 3 minutos). Para reaccionar al instante a un commit, se configura un *webhook*.

## En la práctica

- **Repositorio de configuración** separado del código, a menudo uno por entorno o con carpetas por entorno (con Kustomize o Helm).
- **Secretos**: nunca en claro en Git. Se cifran (Sealed Secrets, SOPS) o se referencian desde un gestor externo (External Secrets).
- **Volver atrás** = revertir el commit. Si se usa `kubectl rollout undo` con `selfHeal`, Argo CD lo deshará en segundos, porque Git manda.
- **Flux** es la otra herramienta principal de GitOps en la CNCF, con los mismos principios.

## Puntos clave

- GitOps: estado declarativo, versionado en Git, extraído y reconciliado por agentes.
- La CI construye y actualiza Git; el agente aplica, y la CI no necesita credenciales del clúster.
- Con `selfHeal`, Argo CD deshizo los cambios manuales en 1,2 s; sin él, solo marcó `OutOfSync`.
- `prune` está desactivado por defecto; Git se consulta cada unos 3 minutos salvo con webhooks.
- Secretos cifrados o externos; la vuelta atrás se hace en Git.

## Referencias

- [OpenGitOps](https://opengitops.dev/).
- Argo CD, [Automated sync policy](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/).
- Argo CD, [FAQ](https://argo-cd.readthedocs.io/en/stable/faq/).
- Flux, [Core concepts](https://fluxcd.io/flux/concepts/).
