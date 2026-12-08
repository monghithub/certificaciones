# Composición y rendimiento

## Objetivos de aprendizaje

- **4.1** Elevar el estado al antecesor común para que dos componentes compartan datos.
- **4.2** Usar el contexto para los datos que lee medio árbol, con un tipo que obligue a tener proveedor.
- **4.3** Extraer lógica con estado a un hook propio.
- **4.4** Explicar cuándo `memo`, `useMemo` y `useCallback` evitan renderizados y cuándo no sirven de nada.
- **4.5** Explicar qué hace React Compiler y cómo cambia la necesidad de memorizar a mano.

## Elevar el estado

En React los datos bajan por props y los cambios suben por funciones. Si dos componentes hermanos necesitan el mismo dato (un filtro y la lista filtrada), el estado se **eleva** al antecesor común más cercano, que se lo pasa a ambos:

```tsx
function Catalogo() {
  const [filtro, setFiltro] = useState("");
  const visibles = productos.filter((p) => p.nombre.includes(filtro));  // estado derivado
  return (
    <>
      <CajaFiltro valor={filtro} onCambio={setFiltro} />
      <ListaProductos productos={visibles} />
    </>
  );
}
```

`CajaFiltro` pasa a ser un **componente controlado**: no guarda el valor, lo recibe y avisa de los cambios. Así hay una sola fuente de verdad para cada dato.

| Situación | Opción |
|---|---|
| Solo un componente usa el dato | Estado local en ese componente |
| Dos hermanos lo necesitan | Elevarlo al padre común |
| Lo leen muchos componentes a distintas profundidades | Contexto |
| Datos del servidor compartidos | Una caché como TanStack Query (lección 3), no un contexto hecho a mano |

## Contexto

Pasar una prop por cinco niveles que no la usan (*prop drilling*) es incómodo y frágil. El **contexto** hace que un proveedor ofrezca un valor y cualquier descendiente lo lea con `useContext`:

```tsx
type Tema = { tema: "claro" | "oscuro"; cambiar: () => void };
const TemaContext = createContext<Tema | null>(null);

export function useTema(): Tema {
  const ctx = useContext(TemaContext);
  if (!ctx) throw new Error("falta TemaProvider");
  return ctx;
}
```

Con `null` como valor por defecto y el *hook* `useTema` que lo comprueba, TypeScript no deja usar el contexto sin estrechar, y un componente fuera del proveedor falla con un mensaje claro. En el laboratorio, renderizarlo sin proveedor lanzó `falta TemaProvider`.

El coste: **cuando cambia el valor del proveedor, se renderizan todos los componentes que lo leen**, aunque estén envueltos en `memo`. React compara el valor con `Object.is`, así que un objeto nuevo en cada render cuenta como cambio. En el laboratorio, un padre con un contador y un proveedor de tema, y un `Boton` con `memo` que lee el tema, tras 10 clics en el contador:

| `value` del proveedor | Renderizados de `Boton` |
|---|---|
| `{ tema, cambiar }` creado en cada render | 11 |
| El mismo objeto con `useMemo(…, [tema])` | 1 |

El tema no cambió ninguna de las 10 veces; el objeto, sí.

## Hooks propios

Un **hook propio** es una función que empieza por `use` y llama a otros hooks. Sirve para dar nombre a una lógica con estado y reutilizarla. La búsqueda de la lección 3, extraída:

```tsx
export function useBusqueda(q: string): Estado {
  const [estado, setEstado] = useState<Estado>({ tipo: "inactivo" });
  useEffect(() => {
    if (q === "") return;
    const ctrl = new AbortController();
    setEstado({ tipo: "cargando" });
    buscar(q, ctrl.signal).then(
      (resultados) => setEstado({ tipo: "ok", resultados }),
      (e: unknown) => { if (!ctrl.signal.aborted) setEstado({ tipo: "error", mensaje: String(e) }); },
    );
    return () => ctrl.abort();
  }, [q]);
  return estado;
}

function Buscador() {
  const [q, setQ] = useState("");
  const estado = useBusqueda(q);
  // …
}
```

En el laboratorio, con `renderHook` de Testing Library, el hook recibió `r` (300 ms) y enseguida `re` (30 ms), y terminó en `{"tipo":"ok","resultados":["re-1"]}`: la cancelación viaja con la lógica extraída.

- Se comparte la **lógica**, no el estado: dos componentes que llaman a `useBusqueda` tienen cada uno su propio `estado`.
- El prefijo `use` no es decorativo: indica que la función sigue las reglas de los hooks (nivel superior, sin condiciones) y permite al *linter* comprobarlas.
- Un buen hook propio describe un propósito (`useBusqueda`, `useTema`), no un ciclo de vida genérico como `useMount`.

## memo, useMemo y useCallback

Cuando un componente se renderiza, **se renderizan también todos sus hijos**, cambien o no sus props. Casi siempre es barato. Cuando no lo es, hay tres herramientas:

- `memo(Componente)`: no lo renderiza si **todas** sus props son iguales según `Object.is` a las del render anterior.
- `useMemo(() => calculo, [deps])`: guarda un valor calculado entre renderizados.
- `useCallback(fn, [deps])`: guarda la misma función entre renderizados.

`Object.is` compara objetos y funciones por **identidad**. Una función flecha escrita en el JSX o un array creado con `filter` son nuevos en cada render, y `memo` deja de servir. El laboratorio tiene un padre con un contador y una `Lista` hija que cuenta sus renderizados, con 10 clics en el contador:

| Padre | Renderizados de `Lista` |
|---|---|
| `<Lista items={ITEMS} onElegir={(s) => elegir(s)} />` | 11 |
| `memo(Lista)` con la misma flecha en el JSX | 11 |
| `memo(Lista)` con `onElegir` en `useCallback` | 1 |
| `memo(Lista)`, `useCallback`, pero `items={ITEMS.filter(…)}` | 11 |

`memo` solo evita trabajo si **todas** las props son estables. Basta una prop nueva en cada render para que la comparación falle y se pague además el coste de comparar.

```mermaid
flowchart TB
    L["<b>¿Se nota lento?</b><br/>medido con el Profiler"]
    N["<b>No memorizar</b><br/>render barato"]
    E["<b>¿Props estables?</b><br/>objetos y funciones"]
    U["<b>useMemo y useCallback</b><br/>en el padre"]
    M["<b>memo en el hijo</b><br/>se salta el render"]
    C["<b>React Compiler</b><br/>lo hace al compilar"]
    L -->|no| N
    L -->|sí| E
    E -->|no| U
    U --> M
    E -->|sí| M
    C -.-> M
    class L,E decision
    class N accion
    class U,M proceso
    class C componente
    class M,C foco
```

```nodos
L:
  titulo: Medir primero
  texto: El Profiler de React y las herramientas del navegador dicen qué componente tarda. Sin medida, memorizar es una suposición.
  enlaces:
    - texto: Profiler
      url: https://react.dev/reference/react/Profiler
N:
  titulo: No memorizar
  texto: La mayoría de los renderizados son baratos. Memorizar añade código y comparaciones sin beneficio.
E:
  titulo: Props estables
  texto: Object.is compara por identidad. Una flecha en el JSX o un array de filter son nuevos en cada render.
U:
  titulo: useMemo y useCallback
  texto: Mantienen la misma referencia mientras no cambien sus dependencias. Solo sirven si alguien compara esa referencia.
M:
  concepto: memo
C:
  concepto: react-compiler
```

Antes de memorizar, la guía de React propone arreglos que lo hacen innecesario: pasar JSX como `children` para que el padre no recree al hijo, mantener el estado lo más local posible y evitar efectos que encadenan actualizaciones.

| Situación | Opción |
|---|---|
| Un componente barato | Nada |
| Un componente caro que se renderiza con las mismas props, medido | `memo`, y props estables con `useMemo` y `useCallback` |
| Un cálculo caro en el render | `useMemo` |
| Una función que es dependencia de un efecto | `useCallback`, o moverla dentro del efecto |
| Proyecto con React Compiler activado | Escribir sin memorizar a mano; el compilador lo hace |

## React Compiler

**React Compiler** analiza los componentes al compilar y añade la memorización por su cuenta, con más detalle que a mano (puede memorizar dentro de un componente, valor a valor). La versión **1.0** es estable desde octubre de 2025. Solo actúa sobre código que cumple las reglas de React (componentes puros, hooks en el nivel superior); lo que no puede analizar lo deja sin optimizar.

Con @vitejs/plugin-react 6 y Vite 8, se activa con Babel:

```ts
import babel from "@rolldown/plugin-babel";
import react, { reactCompilerPreset } from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react(), babel({ presets: [reactCompilerPreset()] })],
});
```

El plugin ofrece también un compilador nativo en Rust (`react({ compiler: true })`), que su documentación marca como experimental.

En el laboratorio, el mismo `PadreSinMemo` de la tabla anterior (sin `memo`, con la flecha en el JSX), compilado con babel-plugin-react-compiler 1.0.0, dio **1 renderizado** de `Lista` en lugar de 11. El compilador guardó el elemento `<Lista …>` y la función, y React se saltó el hijo.

## Puntos clave

- El estado se eleva al antecesor común; los hijos lo reciben por props y avisan con funciones.
- El contexto evita pasar props por muchos niveles, pero todos sus consumidores se renderizan cuando cambia el valor: un objeto nuevo en cada render dio 11 renderizados frente a 1 con `useMemo`.
- `createContext<T | null>(null)` con un hook que comprueba el proveedor da tipos exactos y un error claro.
- Un hook propio comparte lógica, no estado.
- `memo` solo funcionó con todas las props estables: 11 renderizados con una flecha o un `filter` en el JSX, 1 con `useCallback`.
- Se mide antes de memorizar; la mayoría de los renderizados son baratos.
- React Compiler 1.0 dejó en 1 los renderizados del componente sin memorizar a mano.

## Referencias

- React, [Sharing State Between Components](https://react.dev/learn/sharing-state-between-components) y [Thinking in React](https://react.dev/learn/thinking-in-react).
- React, [Passing Data Deeply with Context](https://react.dev/learn/passing-data-deeply-with-context).
- React, [Reusing Logic with Custom Hooks](https://react.dev/learn/reusing-logic-with-custom-hooks) y [Rules of Hooks](https://react.dev/reference/rules/rules-of-hooks).
- React, [memo](https://react.dev/reference/react/memo), [useMemo](https://react.dev/reference/react/useMemo), [useCallback](https://react.dev/reference/react/useCallback) y [Profiler](https://react.dev/reference/react/Profiler).
- React, [React Compiler](https://react.dev/learn/react-compiler), [Installation](https://react.dev/learn/react-compiler/installation) y [React Compiler v1.0](https://react.dev/blog/2025/10/07/react-compiler-1).
- Vite, [plugin-react](https://vite.dev/plugins/).
