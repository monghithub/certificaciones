# Operar y evolucionar

## Objetivos de aprendizaje

- **5.1** Usar una pasarela de API y localizar servicios.
- **5.2** Evolucionar las APIs sin romper a los consumidores.
- **5.3** Probar la integración con contratos en lugar de entornos completos.
- **5.4** Exigir la observabilidad mínima.

## Pasarela y descubrimiento

Con decenas de servicios, los clientes no deben conocerlos todos:

- Una **pasarela de API** (*API gateway*) es el punto de entrada único: enruta las peticiones y concentra lo común (autenticación con OIDC, límites de peticiones, TLS).
- Un **BFF** (*Backend for Frontend*) es una pasarela específica para un tipo de cliente (la aplicación móvil, la web), que agrega lo que esa interfaz necesita.
- La pasarela **no** debe contener lógica de negocio: se convertiría en un monolito en la puerta.

Para que un servicio encuentre a otro sin direcciones fijas, se usa el **descubrimiento de servicios**. En Kubernetes lo da un `Service`: un nombre DNS estable (`inventario.tienda.svc`) que reparte entre las réplicas sanas.

## Evolucionar las APIs

La independencia exige que un servicio pueda cambiar **sin romper** a quien lo usa:

- Cambios **compatibles** siempre que se pueda: añadir campos opcionales o endpoints nuevos, nunca quitar ni cambiar el significado de lo existente.
- Los consumidores deben **tolerar** campos que no conocen.
- Para un cambio incompatible, una **versión nueva** (`/v2/…`) conviviendo con la antigua mientras los consumidores migran, y luego retirar la vieja.
- Lo mismo con los eventos: esquemas versionados.

## Contratos en lugar de entornos completos

Probar la integración levantando todos los servicios a la vez es lento y frágil, y vuelve a acoplar los despliegues. Las **pruebas de contrato dirigidas por el consumidor** (Pact, por ejemplo) lo resuelven:

1. El consumidor escribe, en sus pruebas, qué peticiones hará y qué respuesta espera: el **contrato**.
2. El proveedor **verifica** en su CI que cumple todos los contratos de sus consumidores.
3. Si un cambio del proveedor rompe un contrato, su CI falla **antes** de desplegar.

Cada servicio se prueba por separado y se despliega solo.

## Observabilidad, condición necesaria

Un fallo que cruza cinco servicios es imposible de diagnosticar sin:

- **Trazas distribuidas** que propaguen `traceparent` entre servicios.
- **Logs estructurados** con el `trace_id`.
- **Métricas RED** por servicio y alertas por SLO.

Todo ello está en el tema de observabilidad. Sin esto, no conviene tener microservicios en producción.

## Puntos clave

- Pasarela de API como entrada única, sin lógica de negocio; BFF por tipo de cliente.
- En Kubernetes, un `Service` da un nombre estable para localizar a otro servicio.
- APIs con cambios compatibles; versiones nuevas que conviven con las viejas para los incompatibles.
- Pruebas de contrato dirigidas por el consumidor en lugar de entornos completos.
- Trazas, logs correlacionados y métricas: sin observabilidad, no hay microservicios operables.

## Referencias

- Chris Richardson, [API gateway](https://microservices.io/patterns/apigateway.html).
- Microsoft, [Backends for Frontends pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends).
- Kubernetes, [Service](https://kubernetes.io/docs/concepts/services-networking/service/).
- [Pact](https://docs.pact.io/).
