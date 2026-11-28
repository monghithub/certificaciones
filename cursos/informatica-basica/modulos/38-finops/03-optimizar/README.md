# Optimizar

## Objetivos de aprendizaje

- **3.1** Distinguir la optimización de uso de la de tarifas.
- **3.2** Elegir el modelo de compra según la carga.
- **3.3** Estimar el coste antes de desplegar.
- **3.4** Reducir el coste de una aplicación con IA.

## Uso y tarifas

- **Optimizar el uso**: consumir menos. Apagar lo que no se usa, ajustar tamaños, escalar con la demanda, borrar discos y copias huérfanas.
- **Optimizar las tarifas**: pagar menos por lo mismo, con compromisos de uso, capacidad sobrante o acuerdos.

**Primero el uso, luego las tarifas.** Si compras un compromiso de tres años para máquinas el doble de grandes de lo necesario, fijas el desperdicio.

| Carga | Modelo de compra |
|---|---|
| Estable y previsible | Compromiso de uso |
| Variable o de prueba | Pago por uso |
| Interrumpible (lotes, integración continua) | Capacidad sobrante |
| Esporádica | Sin servidor |

## Estimar antes de desplegar

[Infracost](https://github.com/infracost/infracost) (Apache 2.0) estima el coste de la infraestructura como código (Terraform, Terragrunt, CloudFormation y AWS CDK) **antes** de crearla.

```bash
infracost setup     # autenticación y configuración
infracost scan      # analiza el proyecto
```

Integrado en la revisión de código, quien propone un cambio ve cuánto costará.

```mermaid
flowchart LR
    C["<b>Cambio</b><br/>en el código"]
    E["<b>Estimación</b>"]
    R["<b>Revisión</b>"]
    D["<b>Despliegue</b>"]
    M["<b>Coste real</b>"]
    C --> E
    E --> R
    R --> D
    D --> M
    M -.-> C
    class C accion
    class E proceso
    class R decision
    class D accion
    class M dato
    class E foco
```

```nodos
C:
  titulo: Cambio
  texto: Una petición de cambio sobre la infraestructura como código.
E:
  titulo: Estimación
  texto: Cuesta menos corregir aquí que cuando llega la factura.
R:
  titulo: Revisión
  texto: El coste es un dato más de la revisión, junto a la seguridad y el rendimiento.
D:
  titulo: Despliegue
  texto: Se crea la infraestructura.
M:
  titulo: Coste real
  texto: Se compara con la estimación para mejorarla y detectar anomalías.
```

## El coste de la IA

| Palanca | Cómo ayuda |
|---|---|
| Modelo más pequeño cuando basta | Precio menor por token |
| Menos contexto | Menos tokens de entrada |
| Salidas acotadas | Menos tokens de salida, los más caros en muchos proveedores |
| Caché de respuestas o de *prompt* | No se paga dos veces lo mismo |
| Procesar por lotes lo que no urge | Tarifas menores donde existen |
| Límites por usuario y por agente | Evita sorpresas |

El tema Contexto de código para agentes trata cómo reducir los tokens de entrada al programar.

## Puntos clave

- Optimiza primero el uso y después las tarifas.
- El compromiso es para lo estable; la capacidad sobrante, para lo interrumpible.
- Estima el coste en la revisión de código.
- En IA, las palancas son el modelo, los tokens, la caché, los lotes y los límites.

## Referencias

- FinOps Foundation, [marco](https://www.finops.org/framework/).
- [Infracost](https://github.com/infracost/infracost).
