# Estado y efectos

## Objetivos de aprendizaje

- **2.1** Usar `useState` sabiendo que cada renderizado ve una instantánea del estado, y cuándo hace falta la actualización funcional.
- **2.2** Modelar estados con `useReducer` y una unión discriminada para que los estados imposibles no compilen.
- **2.3** Sincronizar con un sistema externo con `useEffect`: dependencias y función de limpieza.
- **2.4** Explicar qué hace `StrictMode` en desarrollo y por qué monta dos veces los efectos.
- **2.5** Distinguir el estado derivado del duplicado y evitar los efectos que no hacen falta.

## useState

`useState` da a un componente una variable que **sobrevive entre renderizados** y una función para cambiarla. Cambiarla pide un nuevo renderizado; una variable local normal se perdería al volver a llamar a la función.

```tsx
const [n, setN] = useState(0);              // TypeScript infiere number
const [usuario, setUsuario] = useState<Usuario | null>(null);  // tipo explícito si el inicial no basta
```

Cada renderizado ve una **instantánea**: dentro de un manejador, `n` vale lo que valía cuando se renderizó, aunque se llame a `setN`. En el laboratorio, con dos botones que llaman tres veces seguidas a su función:

```tsx
<button onClick={() => { setN(n + 1); setN(n + 1); setN(n + 1); }}>n {n}</button>
<button onClick={() => { setM((x) => x + 1); setM((x) => x + 1); setM((x) => x + 1); }}>m {m}</button>
```

tras un clic en cada uno, los botones mostraron `n 1` y `m 3`. Las tres llamadas a `setN(n + 1)` piden lo mismo, `setN(0 + 1)`. La **forma funcional** `setM((x) => x + 1)` recibe el valor pendiente y las encadena.

| Situación | Opción |
|---|---|
| El valor nuevo no depende del anterior (`setNombre(e.target.value)`) | `setX(valor)` |
| El valor nuevo depende del anterior y puede haber varias actualizaciones seguidas | `setX((prev) => …)` |
| Un objeto o un array en el estado | Crear uno nuevo (`{ ...prev, campo }`, `[...lista, item]`), no mutarlo: React compara con `Object.is` |
| Varias variables que cambian juntas según reglas | `useReducer` |

## useReducer con uniones discriminadas

Una petición suele modelarse con varias variables: `cargando`, `error`, `datos`. Con tres booleanos y opcionales caben combinaciones absurdas (`cargando` y `error` a la vez, `datos` con `error`). Una **unión discriminada** (ver el tema TypeScript, lección 2) deja solo las válidas:

```tsx
type Estado =
  | { tipo: "inactivo" }
  | { tipo: "cargando" }
  | { tipo: "ok"; resultados: string[] }
  | { tipo: "error"; mensaje: string };

type Accion =
  | { tipo: "buscar" }
  | { tipo: "recibir"; resultados: string[] }
  | { tipo: "fallar"; mensaje: string };

function reductor(estado: Estado, accion: Accion): Estado {
  switch (accion.tipo) {
    case "buscar":  return { tipo: "cargando" };
    case "recibir": return { tipo: "ok", resultados: accion.resultados };
    case "fallar":  return { tipo: "error", mensaje: accion.mensaje };
    default: {
      const imposible: never = accion;  // falla al compilar si falta un caso
      return imposible;
    }
  }
}

const [estado, despachar] = useReducer(reductor, { tipo: "inactivo" });
```

El **reductor** es una función pura: recibe el estado y una acción y devuelve el estado siguiente. Se prueba sin React, como cualquier función. Y `tsc` vigila los dos lados. En el laboratorio:

```text
reductor({ tipo: "inactivo" }, { tipo: "recibir" })
error TS2345: Argument of type '{ tipo: "recibir"; }' is not assignable to parameter of type 'Accion'.
  Property 'resultados' is missing in type '{ tipo: "recibir"; }' but required in type …

function contar(e: Estado) { return e.resultados.length; }
error TS2339: Property 'resultados' does not exist on type 'Estado'.
  Property 'resultados' does not exist on type '{ tipo: "inactivo"; }'.
```

Para leer `resultados` hay que estrechar antes con `if (e.tipo === "ok")`. En JSX es lo mismo: `{estado.tipo === "ok" && <ul>…</ul>}`.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Inactivo
    Inactivo --> Cargando: buscar
    Cargando --> Ok: recibir
    Cargando --> Error: fallar
    Ok --> Cargando: buscar
    Error --> Cargando: buscar
```

```nodos
Inactivo:
  titulo: Inactivo
  texto: Estado inicial, sin búsqueda. No lleva datos.
Cargando:
  titulo: Cargando
  texto: Hay una petición en curso. La interfaz muestra un indicador con role status.
  seccion: 45-react-con-typescript/03-datos-del-servidor#estados-de-carga-y-error
Ok:
  titulo: Ok
  texto: Es el único estado con resultados; TypeScript obliga a comprobar el tipo antes de leerlos.
Error:
  titulo: Error
  texto: Lleva el mensaje. No puede tener resultados a la vez, porque el tipo no lo permite.
```

| Situación | Opción |
|---|---|
| Un valor independiente (un texto, un interruptor) | `useState` |
| Varios valores que cambian juntos según eventos con nombre | `useReducer` con una unión de acciones |
| Lógica de transiciones que conviene probar sin interfaz | `useReducer`: el reductor es una función pura |

## useEffect y la limpieza

Un **efecto** sincroniza el componente con algo **fuera de React**: una conexión, una suscripción, un temporizador, una petición. Se ejecuta después de confirmar el renderizado, y vuelve a ejecutarse cuando cambia alguna de sus **dependencias**.

```tsx
export function Chat({ sala }: { sala: string }) {
  useEffect(() => {
    const conexion = conectar(sala);
    return () => conexion.cerrar();   // limpieza
  }, [sala]);
  return <p>Sala: {sala}</p>;
}
```

- La **lista de dependencias** contiene todos los valores reactivos (props, estado y lo que se calcula con ellos) que usa el efecto. Sin lista, se ejecuta tras cada renderizado; con `[]`, solo al montar.
- La **limpieza** deshace lo que hizo el efecto. React la llama antes de volver a ejecutarlo con dependencias nuevas y al desmontar el componente.
- Si `sala` cambia de `general` a `ventas`, React desconecta `general` y conecta `ventas`. Sin limpieza, la primera conexión quedaría abierta.

La regla del *linter* `react-hooks/exhaustive-deps` avisa de las dependencias que faltan. Quitar una dependencia para que el efecto «no se ejecute tanto» deja un efecto que usa valores viejos.

## StrictMode y el doble efecto

`<StrictMode>` activa comprobaciones **solo en desarrollo**. Entre otras, renderiza dos veces cada componente y, al montarlo, ejecuta el efecto, su limpieza y el efecto otra vez. Así aflora un efecto sin limpieza: si conectar dos veces deja dos conexiones abiertas, el fallo aparece ya en desarrollo y no tras varias navegaciones en producción.

El componente `Chat` del laboratorio anota cada renderizado, cada conexión y cada desconexión. En Chromium:

| Servidor | `StrictMode` | Registro al cargar la página |
|---|---|---|
| `vite` (desarrollo) | Sí | `render`, `render`, `conectar`, `desconectar`, `conectar` |
| `vite` (desarrollo) | No | `render`, `conectar` |
| `vite preview` (build de producción) | Sí | `render`, `conectar` |

Vitest con jsdom dio el mismo registro de desarrollo. En producción, `StrictMode` no hace nada.

```mermaid
sequenceDiagram
    participant R as React en desarrollo
    participant C as Componente Chat
    participant S as Servidor de chat
    R->>C: renderizar dos veces
    R->>S: efecto, conectar
    Note over R,S: StrictMode simula desmontar y montar
    R->>S: limpieza, desconectar
    R->>S: efecto, conectar
    Note over C,S: con limpieza queda una conexión, sin ella quedarían dos
```

```nodos
R:
  concepto: strict-mode
C:
  concepto: componente
S:
  concepto: efecto
```

La respuesta correcta a «mi efecto se ejecuta dos veces» es **escribir la limpieza**, no quitar `StrictMode` ni poner una bandera que impida la segunda ejecución. Si el efecto es correcto, el usuario no nota la diferencia entre conectar una vez y conectar, desconectar y conectar.

## Estado derivado y efectos que sobran

Si un valor se puede calcular con las props o el estado que ya hay, **no es estado**: se calcula durante el renderizado. Copiarlo en otro `useState` crea dos fuentes de verdad que se desincronizan. En el laboratorio, con dos versiones del total de un carrito:

```tsx
function TotalCopiado({ lineas }: { lineas: Linea[] }) {
  const [total] = useState(lineas.reduce((s, l) => s + l.precio, 0));  // solo usa el valor inicial
  return <p>copiado {total}</p>;
}

function TotalDerivado({ lineas }: { lineas: Linea[] }) {
  const total = lineas.reduce((s, l) => s + l.precio, 0);              // se recalcula en cada render
  return <p>derivado {total}</p>;
}
```

Tras pasar de una línea de 10 a dos líneas (10 y 5), el primero seguía en `copiado 10` y el segundo mostraba `derivado 15`. El argumento de `useState` solo se usa en el primer renderizado.

El arreglo habitual con un efecto (`useEffect(() => setTotal(…), [lineas])`) funciona, pero pinta primero el valor viejo, hace un renderizado más y añade código. La guía de React lo llama un efecto innecesario.

| Situación | Opción |
|---|---|
| Valor calculable a partir de props o estado | Calcularlo en el render (`const total = …`) |
| Cálculo caro de verdad, medido | Calcularlo igual, envuelto en `useMemo` |
| Reiniciar todo el estado cuando cambia una prop | Una `key` distinta (lección 1) |
| Algo que pasa porque el usuario hizo algo (enviar, comprar) | El manejador del evento, no un efecto |
| Sincronizar con un sistema externo mientras el componente está en pantalla | `useEffect` con limpieza |

## Puntos clave

- Cada renderizado ve una instantánea del estado: tres `setN(n + 1)` seguidos sumaron 1; con `setM((x) => x + 1)`, 3.
- Una unión discriminada con `useReducer` hace que `tsc` rechace la acción sin datos (TS2345) y la lectura sin estrechar (TS2339).
- Un efecto sincroniza con algo externo; sus dependencias son todos los valores reactivos que usa y su limpieza deshace lo que hizo.
- `StrictMode` en desarrollo renderizó dos veces y registró conectar, desconectar, conectar; en el build de producción, una sola vez.
- El doble efecto se arregla con una limpieza correcta, no quitando `StrictMode`.
- Lo que se puede calcular no se guarda: el total copiado en `useState` se quedó en 10 cuando el derivado ya mostraba 15.

## Referencias

- React, [State: A Component's Memory](https://react.dev/learn/state-a-components-memory) y [Queueing a Series of State Updates](https://react.dev/learn/queueing-a-series-of-state-updates).
- React, [useReducer](https://react.dev/reference/react/useReducer) y [Extracting State Logic into a Reducer](https://react.dev/learn/extracting-state-logic-into-a-reducer).
- React, [Synchronizing with Effects](https://react.dev/learn/synchronizing-with-effects), [Lifecycle of Reactive Effects](https://react.dev/learn/lifecycle-of-reactive-effects) y [useEffect](https://react.dev/reference/react/useEffect).
- React, [StrictMode](https://react.dev/reference/react/StrictMode).
- React, [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure) y [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect).
