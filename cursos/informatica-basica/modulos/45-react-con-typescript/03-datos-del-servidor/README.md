# Datos del servidor

## Objetivos de aprendizaje

- **3.1** Pedir datos en un efecto con `fetch` y representar los estados de carga y error.
- **3.2** Explicar por qué una búsqueda puede mostrar el resultado de una consulta antigua.
- **3.3** Evitar la condición de carrera con `AbortController` o con una bandera en la limpieza.
- **3.4** Decidir cuándo usar TanStack Query en lugar de hacerlo a mano, y qué resuelve.

Lo que pasa en la red (métodos, códigos de estado, caché, CORS) está en el tema **HTTP y la web**. Esta lección trata de cómo lo vive un componente.

## Pedir datos en un efecto

Mostrar datos del servidor es sincronizar el componente con un sistema externo, así que, sin bibliotecas, se hace en un efecto. El buscador del laboratorio:

```tsx
export function Buscador() {
  const [q, setQ] = useState("");
  const [estado, setEstado] = useState<Estado>({ tipo: "inactivo" });

  useEffect(() => {
    if (q === "") return;
    setEstado({ tipo: "cargando" });
    fetch(`/api/buscar?q=${encodeURIComponent(q)}`)
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json() as Promise<{ resultados: string[] }>;
      })
      .then((d) => setEstado({ tipo: "ok", resultados: d.resultados }))
      .catch((e: unknown) => setEstado({ tipo: "error", mensaje: String(e) }));
  }, [q]);
  // …
}
```

- `fetch` **no rechaza** la promesa con un 404 o un 500: solo con un fallo de red. Hay que mirar `r.ok` o `r.status`.
- `r.json() as Promise<…>` es una afirmación, no una comprobación. Si la respuesta puede no tener esa forma, se valida en el borde (tema TypeScript, lección 4).
- `encodeURIComponent` evita que un `&` o un `#` en la consulta rompa la URL.

## Estados de carga y error

Una petición tiene al menos cuatro situaciones, y la interfaz debe mostrar algo en cada una. Con la unión discriminada de la lección 2:

```tsx
{estado.tipo === "cargando" && <p role="status">Cargando…</p>}
{estado.tipo === "error" && <p role="alert">{estado.mensaje}</p>}
{estado.tipo === "ok" && (
  <ul aria-label="resultados">
    {estado.resultados.map((r) => <li key={r}>{r}</li>)}
  </ul>
)}
```

`role="status"` y `role="alert"` hacen que un lector de pantalla anuncie el cambio, y además permiten encontrarlos por rol en las pruebas (lección 5).

| Situación | Qué mostrar |
|---|---|
| Aún no se ha pedido nada | Nada, o una invitación a buscar |
| Petición en curso | Un indicador; si ya había datos, se pueden mantener mientras tanto |
| Error de red o código 4xx/5xx | Un mensaje, a ser posible con opción de reintentar |
| Respuesta correcta pero vacía | «Sin resultados», no una lista vacía muda |

## La condición de carrera

Cada pulsación cambia `q` y lanza una petición. Las respuestas **no tienen por qué llegar en orden**: una consulta corta (más resultados, peor índice) puede tardar más que una larga. Si la respuesta vieja llega la última, sobrescribe a la buena.

La API falsa del laboratorio, un *middleware* de Vite, tarda 800 ms en responder a las consultas de una letra y 100 ms a las demás. Se escribió `re` en Chromium, con 50 ms entre teclas:

| Versión | A los ~250 ms | Al final | Peticiones |
|---|---|---|---|
| Sin cancelar | `re-1`, `re-2` | `r-1`, `r-2` | 2, ambas completas |
| Con `AbortController` | `re-1`, `re-2` | `re-1`, `re-2` | `?q=r` acabó en `net::ERR_ABORTED` |

Sin cancelar, el usuario ve el resultado correcto y, medio segundo después, la lista **cambia sola** a la de `r`, con `re` aún escrito en el campo. No hay error en la consola. La prueba de Vitest con un `fetch` falso (300 ms frente a 30 ms) dio lo mismo: `["r-1","r-2"]` sin cancelar y `["re-1","re-2"]` cancelando.

```mermaid
sequenceDiagram
    participant U as Usuario
    participant B as Buscador
    participant S as Servidor
    U->>B: escribe r
    B->>S: GET buscar?q=r, tarda 800 ms
    U->>B: escribe re
    B->>S: GET buscar?q=re, tarda 100 ms
    S-->>B: resultados de re
    Note over B: muestra re-1 y re-2
    S-->>B: resultados de r, llegan tarde
    Note over B: sin cancelar, los pinta encima
```

```nodos
U:
  titulo: Usuario
  texto: Escribe más rápido de lo que responde el servidor. Cada pulsación cambia la dependencia q del efecto.
B:
  concepto: condicion-de-carrera
S:
  titulo: Servidor
  texto: Responde en el orden que le conviene. HTTP no garantiza que dos peticiones independientes terminen en el orden en que salieron.
  seccion: 45-react-con-typescript/03-datos-del-servidor#arreglarla-abortcontroller-o-bandera
```

## Arreglarla: AbortController o bandera

La limpieza del efecto se ejecuta **antes** del efecto siguiente. Es el sitio natural para invalidar la petición anterior.

**Con `AbortController`**, la petición vieja se cancela de verdad:

```tsx
useEffect(() => {
  if (q === "") return;
  const ctrl = new AbortController();
  setEstado({ tipo: "cargando" });
  fetch(`/api/buscar?q=${encodeURIComponent(q)}`, { signal: ctrl.signal })
    .then(/* … */)
    .catch((e: unknown) => {
      if (e instanceof DOMException && e.name === "AbortError") return;  // cancelada a propósito
      setEstado({ tipo: "error", mensaje: String(e) });
    });
  return () => ctrl.abort();
}, [q]);
```

Al llamar a `abort()`, el navegador corta la petición y la promesa de `fetch` se rechaza con un `DOMException` de nombre `AbortError`. Ese rechazo hay que **ignorarlo**: si no, la cancelación se mostraría como un error.

**Con una bandera**, la petición sigue, pero su respuesta se descarta:

```tsx
useEffect(() => {
  let ignorar = false;
  fetch(url).then((r) => r.json()).then((d) => { if (!ignorar) setRes(d.resultados); });
  return () => { ignorar = true; };
}, [q]);
```

En el laboratorio, la versión con bandera hizo las 2 peticiones y mostró `["re-1"]`, la correcta. Es la forma que usa la documentación de React.

| Situación | Opción |
|---|---|
| `fetch` o una API que acepte `signal` | `AbortController`: libera la conexión y el servidor puede dejar de trabajar |
| Una API que no se puede cancelar (una promesa de una biblioteca) | La bandera `ignorar` |
| Escribir en el servidor (POST, pagos) | Cancelar en el cliente no deshace lo que ya llegó al servidor; se diseña con idempotencia |
| Muchas pantallas que piden datos, con caché y reintentos | Una biblioteca de datos (TanStack Query) |

Las dos soluciones arreglan también el aviso de StrictMode: el efecto de desarrollo que se monta dos veces cancela o ignora la primera petición.

## TanStack Query

Hacerlo a mano en cada componente obliga a repetir estados, cancelación y manejo de errores, y deja sin resolver la **caché**: dos componentes que muestran el mismo usuario hacen dos peticiones. TanStack Query gestiona el **estado del servidor** (datos que no son del cliente y pueden quedar desfasados) a partir de una **clave** (`queryKey`) y una función que los obtiene (`queryFn`):

```tsx
function Nombre({ id }: { id: number }) {
  const { data, isPending, isError } = useQuery({
    queryKey: ["usuario", id],
    queryFn: ({ signal }) => cargarUsuario(id, signal),
  });
  if (isPending) return <p>Cargando…</p>;
  if (isError) return <p>Error</p>;
  return <p>{data.nombre}</p>;
}
```

En el laboratorio, con @tanstack/react-query 5.108.2:

- Tres componentes `Nombre` con `id` 1, 1 y 2 dentro del mismo `QueryClientProvider` hicieron **2 peticiones**, una por clave.
- Un componente desmontado mientras su petición estaba en curso dejó `signal.aborted` en `true`: la biblioteca cancela si la `queryFn` usa la señal.
- Tras `if (isPending)` e `if (isError)`, TypeScript estrecha `data` y deja leer `data.nombre` sin comprobar `undefined`.

Según su documentación, los valores por defecto son conservadores: los datos se consideran desfasados al instante (`staleTime` 0) y se vuelven a pedir al montar otro componente con la misma clave, al volver a la ventana o al reconectar; las consultas que fallan se reintentan 3 veces en el cliente, y las que nadie usa se borran de la caché a los 5 minutos (`gcTime`). En las pruebas conviene `retry: false` y un `QueryClient` nuevo por prueba.

```mermaid
flowchart LR
    A["<b>Nombre id 1</b>"]
    B["<b>Nombre id 1</b>"]
    C["<b>Nombre id 2</b>"]
    Q["<b>QueryClient</b><br/>caché por queryKey"]
    S["<b>Servidor</b><br/>2 peticiones"]
    A --> Q
    B --> Q
    C --> Q
    Q --> S
    class A,B,C componente
    class Q servicio
    class S dato
    class Q foco
```

```nodos
A:
  concepto: tanstack-query
B:
  titulo: Misma clave
  texto: Comparte la petición en curso y el dato en caché con el otro componente de clave usuario 1.
C:
  titulo: Otra clave
  texto: usuario 2 es otra entrada de la caché, con su propia petición.
Q:
  titulo: QueryClient
  texto: Guarda los datos por queryKey, deduplica peticiones, reintenta, revalida y cancela con AbortSignal.
  enlaces:
    - texto: Query Keys
      url: https://tanstack.com/query/latest/docs/framework/react/guides/query-keys
S:
  titulo: Servidor
  texto: En el laboratorio recibió 2 peticiones para 3 componentes.
```

| Situación | Opción |
|---|---|
| Una petición puntual en una página pequeña | Un efecto con cancelación |
| Los mismos datos en varias pantallas, caché, reintentos, paginación | TanStack Query |
| Un *framework* con carga de datos propia (React Router, Next.js) | Lo que traiga el *framework*; la documentación de React lo recomienda frente a efectos a mano |
| Estado que solo existe en el cliente (un modal abierto, un filtro) | `useState` o `useReducer`, no una biblioteca de datos |

## Puntos clave

- Pedir datos es un efecto; `fetch` no falla con un 404 o un 500, hay que mirar `r.ok`.
- Cada estado de la petición (inactivo, cargando, error, ok) necesita su representación en la interfaz.
- Sin cancelar, el resultado de `r` (800 ms) llegó después del de `re` (100 ms) y lo sustituyó en pantalla sin ningún error.
- `AbortController` en la limpieza canceló `?q=r` (`net::ERR_ABORTED`); el `AbortError` resultante se ignora.
- La bandera `ignorar` también lo arregló, aunque la petición vieja llega a completarse.
- TanStack Query hizo 2 peticiones para 3 componentes con 2 claves y abortó la señal al desmontar durante la carga.
- Sus valores por defecto revalidan a menudo y reintentan 3 veces; en las pruebas, `retry: false`.

## Referencias

- React, [useEffect: Fetching data with Effects](https://react.dev/reference/react/useEffect#fetching-data-with-effects) y [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect).
- MDN, [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) y [AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal).
- MDN, [ARIA: status role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/status_role) y [ARIA: alert role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alert_role).
- TanStack Query, [Overview](https://tanstack.com/query/latest/docs/framework/react/overview), [Query Keys](https://tanstack.com/query/latest/docs/framework/react/guides/query-keys), [Query Cancellation](https://tanstack.com/query/latest/docs/framework/react/guides/query-cancellation), [Important Defaults](https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults) y [Testing](https://tanstack.com/query/latest/docs/framework/react/guides/testing).
