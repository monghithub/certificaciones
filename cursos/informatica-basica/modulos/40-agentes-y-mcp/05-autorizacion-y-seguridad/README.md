# Autorización y seguridad en MCP

## Objetivos de aprendizaje

- **5.1** Situar los papeles de OAuth 2.1 en un servidor MCP remoto.
- **5.2** Explicar cómo descubre el cliente dónde autorizarse y para qué recurso pide el *token*.
- **5.3** Reconocer los riesgos principales y su mitigación.
- **5.4** Aplicar una lista de comprobación antes de instalar un servidor.

## Autorización

La autorización es **opcional** y se aplica a los transportes HTTP. Un servidor stdio toma las credenciales de su entorno.

| Papel en OAuth 2.1 | Quién es |
|---|---|
| Servidor de recursos | El servidor MCP |
| Cliente | El cliente MCP |
| Servidor de autorización | El que emite los *tokens*; puede ir aparte (por ejemplo, Keycloak) |

```mermaid
sequenceDiagram
    participant C as Cliente MCP
    participant S as Servidor MCP
    participant A as Servidor de autorización
    C->>S: petición sin token
    S-->>C: 401 y metadatos del recurso protegido
    C->>S: lee los metadatos (RFC 9728)
    C->>A: autorización con PKCE y resource (RFC 8707)
    A-->>C: token emitido para ese servidor
    C->>S: petición con Authorization Bearer
    Note over S: comprueba que el token es para él
    S-->>C: resultado
```

```nodos
C:
  concepto: cliente-mcp
S:
  concepto: servidor-mcp
A:
  titulo: Servidor de autorización
  texto: Autentica al usuario y emite los tokens. Debe publicar sus metadatos (RFC 8414 u OpenID Connect).
```

Las piezas clave:

- **Metadatos del recurso protegido** (RFC 9728): el servidor **debe** publicarlos para que el cliente descubra el servidor de autorización.
- **Indicador de recurso** (RFC 8707): el cliente **debe** enviar `resource` con la URI del servidor, para que el *token* sirva solo para él.
- **Validación de audiencia**: el servidor **debe** comprobar que el *token* se emitió para él.
- **El *token*, en la cabecera** `Authorization`, nunca en la URL.
- **Registro del cliente**: se prefieren los documentos de metadatos de cliente; el registro dinámico está obsoleto.
- **Permisos**: si faltan, el servidor responde `403` con `insufficient_scope` y el cliente pide más.

## Riesgos y mitigaciones

| Riesgo | En qué consiste | Mitigación |
|---|---|---|
| ***Confused deputy*** | Un servidor que hace de intermediario permite saltarse el consentimiento del usuario | Consentimiento por cliente, comparación exacta de `redirect_uri` y validar `state` |
| **Paso de *tokens*** | Aceptar *tokens* que no son para el servidor, o reenviarlos | Rechazar los que no se emitieron para él |
| **SSRF** | Un servidor malicioso hace que el cliente pida URL internas | HTTPS, bloquear rangos privados, validar redirecciones |
| **Secuestro de identificadores de estado** | Adivinar u obtener un identificador que emitió el servidor | Verificar al llamante en cada petición, identificadores aleatorios y ligados al usuario |
| **Servidor local comprometido** | Un servidor local ejecuta órdenes arbitrarias | Mostrar la orden exacta y pedir consentimiento, aislarlo |
| **Permisos excesivos** | Un *token* amplio aumenta el daño | Pedir el mínimo y ampliar cuando haga falta |

A estos se suma la **inyección de instrucciones**: el texto que devuelve una herramienta entra en el contexto y puede contener órdenes. Se trata en el tema Seguridad de la IA.

## Antes de instalar un servidor

1. ¿Quién lo publica? ¿Es el repositorio oficial?
2. ¿Qué orden exacta se va a ejecutar? ¿Está fijada la versión?
3. ¿Qué permisos necesita? ¿Puede ir en un contenedor sin red o en solo lectura?
4. ¿Qué herramientas modifican o borran? ¿Piden confirmación?
5. ¿A dónde envía tus datos?
6. ¿Qué *token* le das y con qué permisos?

## Puntos clave

- La autorización es opcional y solo para HTTP; stdio usa credenciales del entorno.
- El servidor MCP es el servidor de recursos de OAuth 2.1.
- El cliente descubre la autorización con RFC 9728 y limita el *token* con `resource` (RFC 8707).
- El servidor rechaza los *tokens* que no son para él y no los reenvía.
- Un servidor local es código que se ejecuta en tu equipo: aíslalo.
- Permisos mínimos, ampliados solo cuando haga falta.

## Referencias

- [Autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
- [Buenas prácticas de seguridad](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices).
