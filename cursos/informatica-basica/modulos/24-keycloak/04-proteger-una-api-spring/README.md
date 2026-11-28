# Proteger una API Spring Boot

## Objetivos de aprendizaje

- **4.1** Configurar una API Spring Boot como servidor de recursos de Keycloak.
- **4.2** Validar el emisor y la audiencia de los tokens.
- **4.3** Convertir los roles de Keycloak en autoridades de Spring Security.
- **4.4** Interpretar las respuestas 401 y 403.

El código de esta lección se ha compilado con Spring Boot 3.4 y Java 21, y se ha probado contra Keycloak 26.4 con los usuarios y clientes de las lecciones anteriores.

## Dependencia y configuración

```xml
<dependency>
  <groupId>org.springframework.boot</groupId>
  <artifactId>spring-boot-starter-oauth2-resource-server</artifactId>
</dependency>
```

```yaml
spring:
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: http://127.0.0.1:18180/realms/tienda
          audiences: api-pedidos
```

Con `issuer-uri`, Spring descarga el documento de descubrimiento del realm, obtiene el `jwks_uri` y valida la **firma**, el **emisor** y la **caducidad** de cada token. Con `audiences`, valida además el **`aud`**. No necesitas ninguna biblioteca específica de Keycloak: es OIDC estándar.

## Roles de Keycloak como autoridades de Spring

Spring Security, por defecto, convierte el claim `scope` en autoridades `SCOPE_…`. Los roles de Keycloak están en otros claims, así que hay que decirle dónde mirar:

```java
@Bean
SecurityFilterChain seguridad(HttpSecurity http) throws Exception {
    http.authorizeHttpRequests(a -> a
                    .requestMatchers("/pedidos").hasRole("leer-pedidos")
                    .anyRequest().authenticated())
            .oauth2ResourceServer(o -> o.jwt(Customizer.withDefaults()));
    return http.build();
}

// Keycloak pone los roles de cliente en resource_access.<cliente>.roles
@Bean
JwtAuthenticationConverter jwtAuthenticationConverter() {
    var conversor = new JwtAuthenticationConverter();
    conversor.setJwtGrantedAuthoritiesConverter(ApiPedidos::rolesDeCliente);
    return conversor;
}

@SuppressWarnings("unchecked")
static Collection<GrantedAuthority> rolesDeCliente(Jwt jwt) {
    Map<String, Object> accesos = jwt.getClaimAsMap("resource_access");
    if (accesos == null || !(accesos.get("api-pedidos") instanceof Map<?, ?> api)) {
        return List.of();
    }
    List<String> roles = (List<String>) api.get("roles");
    return roles == null ? List.of()
            : roles.stream().map(r -> (GrantedAuthority) new SimpleGrantedAuthority("ROLE_" + r)).toList();
}
```

`hasRole("leer-pedidos")` busca la autoridad `ROLE_leer-pedidos`; por eso el conversor añade el prefijo `ROLE_`. Se leen los roles **del cliente de la API** (`api-pedidos`) y no los de realm, para que cada API defina sus propios permisos.

## Resultados de la prueba

| Petición | Respuesta |
|---|---|
| Sin token | **401** |
| Token de Ana (audiencia `api-pedidos`, rol `leer-pedidos` por su grupo) | **200** `["pedido-1","pedido-2"]` |
| Token de Luis (audiencia correcta, sin el rol) | **403** `insufficient_scope` |
| Token de `servicio-pedidos` (audiencia `account`) | **401** `invalid_token`: *The aud claim is not valid* |
| ID token de Ana en lugar del token de acceso | **401** `invalid_token`: audiencia no válida |

- **401** (*Unauthorized*): no hay token o no es válido (firma, emisor, caducidad, audiencia). La cabecera `WWW-Authenticate: Bearer error="invalid_token"` explica el motivo.
- **403** (*Forbidden*): el token es válido, pero no tiene los permisos que pide la operación (`insufficient_scope`).

```mermaid
flowchart LR
    PET["<b>Petición a la API</b>"]
    T1{"<b>¿Hay token?</b>"}
    T2{"<b>¿Token válido?</b>"}
    T3{"<b>¿Tiene el rol?</b>"}
    R401["<b>401</b><br/>invalid_token"]
    R403["<b>403</b><br/>insufficient_scope"]
    R200["<b>200</b><br/>pedidos"]
    PET --> T1
    T1 -->|"no"| R401
    T1 -->|"sí"| T2
    T2 -->|"no"| R401
    T2 -->|"sí"| T3
    T3 -->|"no"| R403
    T3 -->|"sí"| R200
    class PET actor
    class T1,T2,T3 decision
    class R401,R403 aviso
    class R200 dato
    class T2 foco
```

```nodos
PET:
  titulo: Petición
  texto: Llega a la API Spring con o sin cabecera Authorization Bearer.
T1:
  titulo: ¿Hay token?
  texto: Sin token, 401.
T2:
  titulo: Validación del token
  texto: Se comprueban la firma, el emisor, la caducidad y la audiencia. El ID token de Ana y el token de servicio-pedidos (audiencia account) fallaron aquí, con 401 y «The aud claim is not valid».
  seccion: 24-keycloak/02-clientes-roles-y-tokens#la-audiencia-el-mapeador-más-olvidado
T3:
  titulo: ¿Tiene el rol leer-pedidos?
  texto: Rol del cliente api-pedidos, leído de resource_access y convertido en la autoridad ROLE_leer-pedidos.
R401:
  titulo: 401 Unauthorized
  texto: No hay token o no es válido. La cabecera WWW-Authenticate explica el motivo.
R403:
  titulo: 403 Forbidden
  texto: El token es válido pero no tiene los permisos. Le pasó a Luis, que no tenía el rol.
R200:
  titulo: 200 OK
  texto: El token de Ana, con la audiencia api-pedidos y el rol heredado de su grupo.
```

## Dónde va cada decisión

En una arquitectura hexagonal, el adaptador de entrada (Spring Security en el controlador) **autentica** y traduce la identidad (`sub`, roles) a datos propios. Las reglas finas («solo puede ver **sus** pedidos») se comprueban dentro, en el caso de uso o el dominio, para que se apliquen entre por donde entre la petición.

## Puntos clave

- `spring-boot-starter-oauth2-resource-server` con `issuer-uri` valida firma, emisor y caducidad usando el descubrimiento del realm.
- Añade `audiences` para validar que el token es para tu API.
- Convierte `resource_access.<api>.roles` en autoridades `ROLE_…` con un `JwtAuthenticationConverter`.
- 401: token ausente o inválido. 403: token válido sin permisos suficientes.
- Las reglas de negocio sobre quién puede hacer qué van dentro de la aplicación, no solo en el filtro.

## Referencias

- Spring Security, [OAuth 2.0 Resource Server JWT](https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/jwt.html).
- Keycloak, [Securing applications with OIDC](https://www.keycloak.org/securing-apps/oidc-layers).
- IETF, [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750), sección 3.1 (códigos de error).
