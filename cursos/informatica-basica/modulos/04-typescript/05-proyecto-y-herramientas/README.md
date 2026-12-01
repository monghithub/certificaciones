# Proyecto y herramientas

## Objetivos de aprendizaje

- **5.1** Configurar `tsconfig.json` para un proyecto de Node.
- **5.2** Ejecutar TypeScript con Node 26 y conocer sus límites.
- **5.3** Probar con `node:test` y comprobar los tipos en la CI.

## tsconfig.json

El proyecto del tema:

```json
{
  "compilerOptions": {
    "module": "nodenext",
    "noEmit": true,
    "noUncheckedIndexedAccess": true,
    "erasableSyntaxOnly": true,
    "verbatimModuleSyntax": true,
    "allowImportingTsExtensions": true,
    "types": ["node"]
  },
  "include": ["src"]
}
```

| Opción | Para qué |
|---|---|
| `module: nodenext` | Módulos como los resuelve Node (ESM con `"type": "module"` en `package.json`) |
| `noEmit` | `tsc` solo comprueba; quien ejecuta es Node |
| `noUncheckedIndexedAccess` | `lista[3]` puede ser `undefined`: obliga a comprobar que existe |
| `erasableSyntaxOnly` | Prohíbe la sintaxis que Node no puede borrar, como `enum` |
| `verbatimModuleSyntax` | Obliga a marcar con `import type` lo que solo es un tipo |
| `allowImportingTsExtensions` | Permite `import … from "./pagos.ts"`, como necesita Node |
| `types: ["node"]` | Desde TypeScript 6, `types` vale `[]`: hay que declarar `@types/node` |

`strict` no aparece porque ya vale `true` por defecto.

Con `noUncheckedIndexedAccess`:

```typescript
const nombres: string[] = ["Ana"];
const n: string = nombres[3];
// error TS2322: Type 'string | undefined' is not assignable to type 'string'.
```

Sin esa opción, compilaría y `n` valdría `undefined` al ejecutar.

## Ejecutar con Node

Node 26 ejecuta `node src/demo.ts` **quitando los tipos**: sustituye la sintaxis de tipos por espacios. Límites, según su documentación:

- **No comprueba tipos**: `tsc --noEmit` sigue siendo necesario.
- Solo admite sintaxis **borrable**. Un `enum` genera código, y falló así:

  ```text
  SyntaxError [ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX]: TypeScript enum is not supported in strip-only mode
  ```

  En su lugar, una unión de literales o un objeto `as const`. `erasableSyntaxOnly` hace que `tsc` lo avise antes (`TS1294`).
- **Ignora `tsconfig.json`**: nada de alias de rutas (`paths`) ni conversión a JavaScript antiguo.
- Las importaciones llevan la extensión `.ts`.

Para una aplicación web con empaquetador (Vite y similares), el empaquetador quita los tipos y `tsc` comprueba.

## Pruebas y CI

`node:test` viene con Node y ejecuta pruebas escritas en TypeScript:

```typescript
import { test } from "node:test";
import assert from "node:assert/strict";

test("rechaza un producto sin nombre", () => {
  assert.throws(() => leerProducto('{"nombre":"","precio":1}'));
});
```

```text
✔ describe una transferencia
✔ rechaza un producto sin nombre
ℹ pass 2
ℹ fail 0
```

En la CI, como mínimo: `tsc --noEmit` (tipos) y `node --test` (pruebas). Para proyectos mayores, Vitest ofrece más funciones (simulaciones, cobertura, modo vigilancia).

## Puntos clave

- `module: nodenext`, `noEmit` y `types: ["node"]` para un proyecto de Node que se ejecuta sin compilar.
- `noUncheckedIndexedAccess` obliga a comprobar los accesos por índice.
- Node 26 ejecuta `.ts` sin comprobar tipos, sin `enum` y sin leer `tsconfig.json`; `erasableSyntaxOnly` lo refleja en `tsc`.
- `node:test` prueba sin dependencias; en la CI, `tsc --noEmit` y las pruebas.

## Referencias

- TypeScript, [TSConfig reference](https://www.typescriptlang.org/tsconfig/).
- Node.js, [Modules: TypeScript](https://nodejs.org/api/typescript.html).
- Node.js, [Test runner](https://nodejs.org/api/test.html).
- Node.js, [Releases](https://nodejs.org/en/about/previous-releases).
