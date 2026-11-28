# Genéricos y tipos utilitarios

## Objetivos de aprendizaje

- **3.1** Escribir funciones genéricas con restricciones.
- **3.2** Derivar tipos con `Partial`, `Pick`, `Omit`, `Record` y `Readonly`.
- **3.3** Usar `as const` y `satisfies` para conservar la información de los valores.

## Genéricos

```typescript
function primero<T>(lista: readonly T[]): T | undefined {
  return lista[0];
}

function campo<T, K extends keyof T>(obj: T, clave: K): T[K] {
  return obj[clave];
}
```

- `T` se deduce de lo que se pasa: `primero(["a", "b"])` devuelve `string | undefined`.
- `K extends keyof T` **restringe** la clave a las propiedades de `T`; `campo(libro, "nombre")` devuelve `string`, y `campo(libro, "color")` no compila.
- `T[K]` es el tipo de esa propiedad.

## Tipos utilitarios

TypeScript incluye tipos que **derivan** uno nuevo de otro, sin repetir definiciones:

```typescript
interface Producto { id: number; nombre: string; precio: number; etiquetas: string[] }

type NuevoProducto = Omit<Producto, "id">;                              // sin id
type CambioProducto = Partial<Pick<Producto, "nombre" | "precio">>;     // nombre y precio, opcionales

function aplicar(p: Readonly<Producto>, cambio: CambioProducto): Producto {
  return { ...p, ...cambio };
}
// aplicar(libro, { precio: 18 }) → { id: 1, nombre: 'libro', precio: 18, etiquetas: [] }
```

| Tipo | Resultado |
|---|---|
| `Partial<T>` | Todas las propiedades opcionales |
| `Pick<T, K>` | Solo las propiedades `K` |
| `Omit<T, K>` | Todas salvo `K` |
| `Record<K, V>` | Objeto con claves `K` y valores `V` |
| `Readonly<T>` | Propiedades de solo lectura |

Con `Readonly`, `p.precio = 1` da `TS2540: Cannot assign to 'precio' because it is a read-only property`. Solo lo comprueba el compilador: el objeto sigue siendo modificable al ejecutar.

## as const y satisfies

`as const` fija un valor como **literal e inmutable**, y de él se puede derivar un tipo:

```typescript
const MONEDAS = ["EUR", "USD", "GBP"] as const;
type Moneda = (typeof MONEDAS)[number];     // "EUR" | "USD" | "GBP"
const m: Moneda = "JPY";                   // error TS2322
```

`satisfies` (TypeScript 4.9) **comprueba** que un valor cumple un tipo **sin cambiar** el tipo deducido:

```typescript
const IVA = { general: 21, reducido: 10, superreducido: 4 } satisfies Record<string, number>;
IVA.reducido;        // 10, y el editor conoce las tres claves
```

Si se hubiera declarado `const IVA: Record<string, number>`, cualquier clave sería válida y `IVA.otro` compilaría. Con `satisfies`, en cambio, una clave inexistente da error (`TS2339: Property 'superreducido' does not exist…` en una versión sin esa clave).

## Puntos clave

- Los genéricos deducen tipos de los argumentos; `extends` los restringe y `keyof` da las claves.
- `Partial`, `Pick`, `Omit`, `Record` y `Readonly` derivan tipos sin repetir definiciones.
- `Readonly` solo actúa al compilar.
- `as const` crea literales inmutables de los que se derivan uniones.
- `satisfies` comprueba un valor sin perder su tipo exacto.

## Referencias

- TypeScript, [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html) y [Keyof type operator](https://www.typescriptlang.org/docs/handbook/2/keyof-types.html).
- TypeScript, [Utility types](https://www.typescriptlang.org/docs/handbook/utility-types.html).
- TypeScript, [TypeScript 4.9: the satisfies operator](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html).
