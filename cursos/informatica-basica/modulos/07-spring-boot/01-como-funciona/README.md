# Cómo funciona Spring Boot

## Objetivos de aprendizaje

- **1.1** Explicar qué añade Spring Boot a Spring.
- **1.2** Elegir los starters de Spring Boot 4 y sus compañeros de pruebas.
- **1.3** Entender la autoconfiguración y consultar el informe de condiciones.
- **1.4** Describir el arranque de una aplicación.

Los ejemplos del tema forman una aplicación compilada y probada con **Spring Boot 4.1.2** y **Java 25**.

## Spring y Spring Boot

**Spring** es el framework: inyección de dependencias, web, datos, transacciones. **Spring Boot** lo hace práctico:

- **Starters**: una dependencia por tecnología, con versiones compatibles entre sí.
- **Autoconfiguración**: configura lo habitual según lo que encuentra.
- **Servidor integrado**: la aplicación es un JAR ejecutable con Tomcat dentro.
- **Funciones de operación**: salud, métricas y configuración externa (Actuator).

## Starters en Spring Boot 4

Spring Boot 4 **modularizó** el proyecto: cada tecnología tiene su starter y su **starter de pruebas**, y sus clases están en paquetes `org.springframework.boot.<módulo>`. Algunos starters cambiaron de nombre; los antiguos siguen funcionando, pero están obsoletos:

| Antes | Spring Boot 4 | Pruebas |
|---|---|---|
| `spring-boot-starter-web` | `spring-boot-starter-webmvc` | `spring-boot-starter-webmvc-test` |
| `spring-boot-starter-data-jpa` | (igual) | `spring-boot-starter-data-jpa-test` |
| `spring-boot-starter-oauth2-resource-server` | `spring-boot-starter-security-oauth2-resource-server` | — |

La aplicación del tema usa `webmvc`, `validation`, `data-jpa` y `actuator`, con sus starters de pruebas. Para migrar rápido una aplicación existente hay *classic starters*, aunque la guía de migración recomienda abandonarlos con el tiempo.

## Autoconfiguración

Spring Boot mira el **classpath** y las **propiedades** y configura lo que falta: si hay un controlador de base de datos y no has definido un `DataSource`, crea uno; si hay Spring MVC, configura el servidor web. Cada autoconfiguración tiene **condiciones** (`@ConditionalOnClass`, `@ConditionalOnMissingBean`…), y la regla clave es que **retrocede si defines tu propio bean**.

```mermaid
flowchart LR
    CP["<b>Classpath</b><br/>driver JDBC presente"]
    PROP["<b>Propiedades</b><br/>spring.datasource.*"]
    COND{"<b>¿Has definido<br/>tu propio DataSource?</b>"}
    AUTO["<b>Autoconfiguración</b><br/>crea un DataSource"]
    TUYO["<b>Tu bean</b><br/>se usa el tuyo"]
    CP --> COND
    PROP --> COND
    COND -->|"no"| AUTO
    COND -->|"sí: retrocede"| TUYO
    class CP,PROP dato
    class COND decision
    class AUTO proceso
    class TUYO componente
    class COND foco
```

```nodos
CP:
  titulo: Classpath
  texto: Lo que traen los starters. "@ConditionalOnClass" comprueba que una clase esté presente.
PROP:
  titulo: Propiedades
  texto: application.properties, variables de entorno o argumentos. Ajustan lo que se autoconfigura.
COND:
  titulo: Condición
  texto: "@ConditionalOnMissingBean: la autoconfiguración retrocede si ya existe un bean de ese tipo. Arranca con --debug para ver el informe de condiciones."
AUTO:
  concepto: autoconfiguracion
TUYO:
  titulo: Tu configuración manda
  texto: Definir el bean tú mismo es la forma normal de sustituir lo que Spring Boot habría creado.
```

Para ver qué se ha aplicado y por qué, arranca con `--debug`:

```text
CONDITIONS EVALUATION REPORT
Positive matches:
   DataSourceAutoConfiguration matched:
   ...
Negative matches:
   ...
```

## El arranque

```java
@SpringBootApplication
@ConfigurationPropertiesScan
public class TiendaApplication {
    public static void main(String[] args) {
        SpringApplication.run(TiendaApplication.class, args);
    }
}
```

`@SpringBootApplication` combina tres cosas: marcar la clase como configuración, activar la autoconfiguración y **buscar componentes** (`@Service`, `@RestController`…) en su paquete y subpaquetes. Por eso la clase principal va en el paquete raíz. Al arrancar el JAR:

```text
 :: Spring Boot ::                (v4.1.2)
Tomcat started on port 8080 (http) with context path '/'
Started TiendaApplication in 2.172 seconds
```

## Puntos clave

- Spring Boot añade starters, autoconfiguración, servidor integrado y funciones de operación sobre Spring.
- En Boot 4 cada tecnología tiene su starter y su starter de pruebas; `spring-boot-starter-web` pasa a `spring-boot-starter-webmvc`.
- La autoconfiguración depende del classpath y las propiedades, y retrocede si defines tu propio bean.
- `--debug` muestra el informe de condiciones.
- `@SpringBootApplication` busca componentes en su paquete y subpaquetes.

## Referencias

- Spring Boot, [Auto-configuration](https://docs.spring.io/spring-boot/reference/using/auto-configuration.html).
- Spring Boot, [Build systems](https://docs.spring.io/spring-boot/reference/using/build-systems.html) (starters).
- Spring Boot, [Spring Boot 4.0 Migration Guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide).
