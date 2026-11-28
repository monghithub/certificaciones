# Configuración

## Objetivos de aprendizaje

- **2.1** Inyectar dependencias por constructor.
- **2.2** Agrupar propiedades en un record con `@ConfigurationProperties` y validarlas.
- **2.3** Cambiar la configuración por entorno con perfiles, variables y argumentos.

## Inyección por constructor

Spring crea los objetos (**beans**) y les pasa sus dependencias. La forma recomendada es **por constructor**:

```java
@Service
public class Catalogo {
    private final ProductoRepository repositorio;
    private final TiendaProperties propiedades;

    public Catalogo(ProductoRepository repositorio, TiendaProperties propiedades) {
        this.repositorio = repositorio;
        this.propiedades = propiedades;
    }
}
```

Con un solo constructor no hace falta `@Autowired`. Las dependencias son `final`, visibles en la firma y fáciles de sustituir en pruebas, sin Spring.

## Propiedades tipadas

```yaml
# application.yml
tienda:
  moneda: EUR
  envio-gratis-desde: 50
```

```java
@Validated
@ConfigurationProperties("tienda")
public record TiendaProperties(@NotBlank String moneda, @PositiveOrZero BigDecimal envioGratisDesde) {}
```

Con `@ConfigurationPropertiesScan` en la clase principal, Spring crea el record con los valores de `tienda.*`. El nombre `envio-gratis-desde` se vincula a `envioGratisDesde` (vinculación flexible). Ventajas frente a `@Value("${…}")` repartido: tipos reales, un solo sitio y **validación al arrancar**. En la prueba, arrancar con `--tienda.envio-gratis-desde=-1` detuvo la aplicación:

```text
APPLICATION FAILED TO START

Binding to target tienda.TiendaProperties failed:

    Property: tienda.envioGratisDesde
    Value: "-1"
    Origin: "tienda.envio-gratis-desde" from property source "commandLineArgs"
    Reason: must be greater than or equal to 0
```

Mejor fallar al arrancar con un mensaje claro que fallar en producción con un valor absurdo.

## Configuración externa

La misma aplicación se configura distinto en cada entorno **sin recompilar**. Spring Boot lee propiedades de muchas fuentes, y las más específicas ganan a las generales. Simplificando, de menos a más prioridad:

| Fuente | Ejemplo |
|---|---|
| `application.yml` dentro del JAR | Valores por defecto |
| `application-{perfil}.yml` | `application-prod.yml` con el perfil `prod` activo |
| Variables de entorno | `TIENDA_ENVIOGRATISDESDE=100` |
| Argumentos de línea de órdenes | `--tienda.envio-gratis-desde=100` |

Los **perfiles** se activan con `spring.profiles.active` (o `SPRING_PROFILES_ACTIVE`). Los secretos (contraseñas, claves) llegan por variables de entorno o un gestor de secretos, **nunca** en el `application.yml` del repositorio.

## Puntos clave

- Inyección por constructor: dependencias `final`, explícitas y fáciles de probar.
- `@ConfigurationProperties` en un record agrupa propiedades con tipos reales.
- Con `@Validated` y anotaciones de validación, una propiedad inválida detiene el arranque con un mensaje claro.
- Los argumentos y las variables de entorno ganan al `application.yml`; los perfiles separan entornos.
- Los secretos nunca van en el `application.yml` del repositorio.

## Referencias

- Spring Boot, [Externalized configuration](https://docs.spring.io/spring-boot/reference/features/external-config.html).
- Spring Boot, [Profiles](https://docs.spring.io/spring-boot/reference/features/profiles.html).
