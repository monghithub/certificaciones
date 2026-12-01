# Patrones de caché

## Objetivos de aprendizaje

- **3.1** Distinguir los patrones de lectura: cache-aside y read-through.
- **3.2** Distinguir los patrones de escritura: write-through y write-behind, con sus riesgos.
- **3.3** Fijar caducidades con variación aleatoria y cachear también lo que no existe.
- **3.4** Servir datos algo antiguos mientras se refrescan, con stale-while-revalidate.

Las pruebas usan Python 3.12 y Redis 8.10. El patrón cache-aside se presenta en el tema de bases de datos NoSQL; aquí se compara con los demás.

## Patrones de lectura

| Patrón | Quién va al origen en un fallo | Comentario |
|---|---|---|
| **Cache-aside** | La aplicación: mira la caché, si no está lee del origen y la guarda | El más común. La caché no sabe nada del origen |
| **Read-through** | La propia caché, que sabe cargar el dato | La aplicación solo habla con la caché; lo ofrecen bibliotecas como Caffeine o la abstracción de caché de Spring |

En Spring, `@Cacheable("productos")` sobre un método aplica cache-aside sin escribir el código de la caché.

## Patrones de escritura

```mermaid
flowchart LR
    subgraph WT["<b>Write-through</b>"]
        A1["<b>Aplicación</b>"] -->|"escribe"| C1[("<b>Caché</b>")]
        C1 -->|"a la vez"| B1[("<b>Base de datos</b>")]
    end
    subgraph WB["<b>Write-behind</b>"]
        A2["<b>Aplicación</b>"] -->|"escribe"| C2[("<b>Caché</b>")]
        C2 -.->|"más tarde, en lotes"| B2[("<b>Base de datos</b>")]
    end
    WT ~~~ WB
    class A1,A2 servicio
    class C1,C2,B1 dato
    class B2 aviso
    class B2 foco
```

```nodos
WT:
  concepto: write-through
A1:
  titulo: Aplicación
  texto: La escritura termina cuando están al día la caché y la base de datos.
C1:
  titulo: Caché al día
  texto: Nunca tiene una versión más antigua que la base de datos, a costa de escrituras más lentas.
B1:
  titulo: Base de datos
  texto: Recibe cada escritura al momento.
WB:
  concepto: write-behind
A2:
  titulo: Aplicación
  texto: La escritura termina en cuanto la caché la acepta; es muy rápida.
C2:
  titulo: Caché como intermediaria
  texto: Acumula los cambios y los lleva al origen en lotes.
B2:
  titulo: Base de datos por detrás
  texto: Si la caché cae antes de escribir, esos cambios se pierden. Solo encaja con datos que se pueden perder, como contadores de visitas.
```

| Patrón | Ventaja | Riesgo |
|---|---|---|
| **Write-through** | La caché siempre está al día | Escrituras más lentas; se cachea lo que quizá nadie leerá |
| **Write-behind** | Escrituras muy rápidas, en lotes | Pérdida de datos si la caché cae; el origen va por detrás |
| **Escribir en el origen y borrar de la caché** | Sencillo; la siguiente lectura recarga | Ventanas de inconsistencia (lección 4) |

Lo más habitual en aplicaciones de negocio es cache-aside para leer y **escribir en el origen y borrar la entrada** para escribir.

## Caducidad con variación y caché negativa

Una función de cache-aside completa, probada contra Redis:

```python
AUSENTE = "__no_existe__"

def obtener_producto(pid, ttl=300):
    clave = f"producto:v1:{pid}"
    v = r.get(clave)
    if v is not None:
        return None if v.decode() == AUSENTE else json.loads(v)
    dato = consultar_bd(pid)
    if dato is None:
        r.set(clave, AUSENTE, ex=30)                                           # caché negativa, corta
    else:
        r.set(clave, json.dumps(dato), ex=ttl + random.randint(0, ttl // 10))  # caducidad con variación
    return dato
```

```text
10 lecturas (5 de un producto, 5 de uno inexistente) → consultas a la BD: 2
TTL del producto: 317 s | TTL del inexistente: 30 s
1000 claves creadas a la vez caducan entre 300 y 330 s, en 31 segundos distintos
```

- **Variación aleatoria:** si mil claves se cargan a la vez con el mismo TTL, caducan a la vez y todas van al origen en el mismo segundo. Con un 10 % de variación, se reparten en 31 segundos.
- **Caché negativa:** sin ella, cada petición de un producto que **no existe** llega a la base de datos, y alguien puede provocarlo a propósito con identificadores inventados. Se guarda un marcador con un TTL corto.
- **Siempre TTL:** aunque haya invalidación, el TTL limita el tiempo que puede vivir un dato equivocado.

## stale-while-revalidate

En lugar de que el primero que encuentra la clave caducada espere al origen, se le sirve la versión **antigua** y se refresca en segundo plano. En HTTP es la directiva `stale-while-revalidate` (RFC 5861):

```text
Cache-Control: max-age=60, stale-while-revalidate=300
```

Durante 60 segundos la respuesta es fresca; los 300 siguientes se puede servir mientras se obtiene la nueva. En una caché de aplicación se consigue guardando el instante de la carga y refrescando en otro hilo cuando se acerca la caducidad.

## Puntos clave

- Cache-aside (la aplicación carga) es el patrón de lectura más común; read-through delega la carga en la caché.
- Write-through mantiene la caché al día a costa de escrituras más lentas; write-behind es rápido pero puede perder datos.
- Lo habitual: escribir en el origen y borrar la entrada de la caché.
- Pon siempre TTL, con variación aleatoria para que no caduque todo a la vez.
- Cachea también los «no existe», con un TTL corto, para proteger el origen.
- stale-while-revalidate sirve lo antiguo mientras se refresca, y nadie espera al origen.

## Referencias

- Spring Framework, [Cache Abstraction](https://docs.spring.io/spring-framework/reference/integration/cache.html).
- Redis, [SET](https://redis.io/docs/latest/commands/set/), opciones `EX` y `NX`.
- IETF, [RFC 5861: HTTP Cache-Control Extensions for Stale Content](https://www.rfc-editor.org/rfc/rfc5861.html).
