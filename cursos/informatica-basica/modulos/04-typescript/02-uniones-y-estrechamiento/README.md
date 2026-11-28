# Uniones y estrechamiento

## Objetivos de aprendizaje

- **2.1** Usar tipos unión y tipos literales.
- **2.2** Estrechar tipos con comprobaciones.
- **2.3** Modelar casos con uniones discriminadas y comprobar la exhaustividad con `never`.
- **2.4** Tratar `null` y `undefined` con el modo estricto.

## Uniones

Un **tipo unión** admite uno de varios tipos: `string | number | null`. Los **tipos literales** restringen a valores concretos: `"EUR" | "USD"`. Juntos sustituyen a muchos enumerados.

## Estrechamiento

Dentro de un `if`, TypeScript **estrecha** el tipo según la comprobación:

```typescript
function longitud(x: string | number | null): number {
  if (x === null) return 0;                 // aquí x es null
  if (typeof x === "string") return x.length;  // aquí x es string
  return x.toString().length;               // aquí solo queda number
}
// longitud("hola") → 4, longitud(12345) → 5, longitud(null) → 0
```

Comprobaciones que estrechan: `typeof`, `===`, `instanceof`, `in` y las funciones de guarda (`x is Tipo`).

## Uniones discriminadas

El equivalente de las clases selladas de Java: un objeto por caso, con una propiedad literal común que indica cuál es.

```typescript
type Pago =
  | { tipo: "tarjeta"; numero: string; centimos: number }
  | { tipo: "transferencia"; iban: string; centimos: number }
  | { tipo: "bizum"; telefono: string; centimos: number };

function describir(pago: Pago): string {
  switch (pago.tipo) {
    case "tarjeta":
      return `Tarjeta acabada en ${pago.numero.slice(-4)}`;   // aquí pago tiene numero
    case "transferencia":
      return `Transferencia a ${pago.iban}`;
    case "bizum":
      return `Bizum a ${pago.telefono}`;
    default: {
      const imposible: never = pago;   // comprobación de exhaustividad
      return imposible;
    }
  }
}
```

En cada `case`, TypeScript sabe qué propiedades tiene `pago`. Salida: `Tarjeta acabada en 1111` y `Bizum a 600123123`.

## Exhaustividad con never

`never` es el tipo **sin valores**. Si se han tratado todos los casos, en el `default` no queda nada y la asignación a `never` es válida. Si falta uno, sobra ese caso y el compilador avisa. Al quitar el `case "bizum"`:

```text
error TS2322: Type '{ tipo: "bizum"; telefono: string; centimos: number; }' is not assignable to type 'never'.
```

El error dice exactamente qué caso falta. Al añadir un tipo de pago nuevo, cada `switch` que no lo trate dejará de compilar.

## null y undefined

Con el modo estricto (activo por defecto), `null` y `undefined` **no** caben en cualquier tipo: `string` no admite `null`, hay que escribir `string | null` y comprobarlo antes de usarlo. Ayudan `?.` (`cliente?.direccion?.ciudad`) y `??` (`nombre ?? "anónimo"`).

## Puntos clave

- Las uniones y los tipos literales describen exactamente los valores posibles.
- `typeof`, `===`, `in` e `instanceof` estrechan el tipo dentro de cada rama.
- Una unión discriminada modela casos con sus datos, como una jerarquía sellada.
- Asignar a `never` en el `default` hace que el compilador detecte los casos olvidados.
- En modo estricto, `null` y `undefined` deben declararse y comprobarse.

## Referencias

- TypeScript, [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html).
- TypeScript, [Everyday types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html).
