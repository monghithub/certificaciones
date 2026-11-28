# Qué es TypeScript

## Objetivos de aprendizaje

- **1.1** Explicar qué añade TypeScript a JavaScript y qué pasa con los tipos al ejecutar.
- **1.2** Entender el tipado estructural.
- **1.3** Distinguir `any` de `unknown`.
- **1.4** Conocer TypeScript 7 y los valores por defecto modernos.

Todo el código del tema se ha comprobado con **TypeScript 7.0.2** y ejecutado con **Node.js 26.13** (LTS desde octubre de 2026).

## Tipos que se borran

TypeScript es **JavaScript con tipos**. El compilador comprueba los tipos y después los **borra**: lo que se ejecuta es JavaScript normal. Consecuencias:

- Los errores de tipos se detectan **antes** de ejecutar, en el editor o con `tsc`.
- En ejecución **no queda ningún tipo**: no se pueden consultar ni sirven para validar datos que llegan de fuera (lección 4).

Node.js 26 ejecuta ficheros `.ts` directamente quitando los tipos, **sin comprobarlos**. Con este fichero:

```typescript
const precio: number = "20";
console.log("se ejecutó igualmente:", precio + 1);
```

`tsc` lo rechaza (`error TS2322: Type 'string' is not assignable to type 'number'`), pero `node ejecuta.ts` imprime `se ejecutó igualmente: 201`. Concatenó en lugar de sumar. Por eso `tsc` debe ejecutarse siempre en la CI.

```mermaid
flowchart LR
    TS["<b>ejecuta.ts</b><br/>const precio: number = &quot;20&quot;"]
    TSC{"<b>tsc</b><br/>comprueba los tipos"}
    NODE["<b>node ejecuta.ts</b><br/>quita los tipos sin comprobarlos"]
    E["<b>error TS2322</b>"]
    R["<b>«201»</b><br/>concatenó en lugar de sumar"]
    TS --> TSC -->|"rechaza"| E
    TS --> NODE -->|"se ejecuta igualmente"| R
    class TS dato
    class TSC decision
    class NODE proceso
    class E idea
    class R aviso
    class TSC foco
```

```nodos
TS:
  titulo: El fichero
  texto: Asigna un texto a una variable declarada como number.
TSC:
  concepto: tsc
NODE:
  concepto: type-stripping
E:
  titulo: Error de tipos
  texto: Type 'string' is not assignable to type 'number'. Se detecta antes de ejecutar.
R:
  titulo: El resultado en ejecución
  texto: "Imprime «se ejecutó igualmente: 201». Por eso tsc debe ejecutarse siempre en la CI."
```

## Tipado estructural

En Java, una clase es compatible con una interfaz si la **declara** (`implements`). En TypeScript basta con que tenga **la misma forma**:

```typescript
interface ConNombre { nombre: string }

const producto = { id: 1, nombre: "libro", precio: 20 };
const n: ConNombre = producto;   // válido: tiene nombre: string
```

Es el **tipado estructural**: lo que importa son las propiedades, no el nombre del tipo. Encaja con JavaScript, donde los objetos se crean sin clases.

Hay una excepción útil: si escribes el **literal** directamente, TypeScript rechaza las propiedades que sobran, porque probablemente son un error de escritura:

```typescript
const literal: ConNombre = { nombre: "libro", precio: 20 };
// error TS2353: Object literal may only specify known properties, and 'precio' does not exist in type 'ConNombre'.
```

## any y unknown

- `any` **desactiva** la comprobación: se puede hacer cualquier cosa con el valor, y los errores reaparecen al ejecutar.
- `unknown` dice «no sé qué es» y **obliga a comprobarlo** antes de usarlo.

```typescript
function procesar(x: unknown) {
  x.toUpperCase();                 // error: 'x' is of type 'unknown'
  if (typeof x === "string") {
    x.toUpperCase();               // válido: aquí x es string
  }
}
```

Para datos de origen desconocido, usa `unknown`, nunca `any`.

## TypeScript 7 y los valores por defecto

- **TypeScript 7** (2026) es un compilador **nativo escrito en Go**. Según su anuncio, compila entre 8 y 12 veces más rápido: el proyecto de VS Code pasa de 125,7 s a 10,6 s. Se instala igual (`npm install -D typescript`) y su comportamiento es el de la versión anterior.
- **TypeScript 6** cambió valores por defecto, y la 7 los mantiene: **`strict` vale `true`** si no se indica, `module` es `esnext` y `types` es `[]` (los paquetes `@types` hay que declararlos).

En el proyecto del tema, sin `"strict"` en el `tsconfig.json`, `function doble(x) { … }` dio el error `TS7006: Parameter 'x' implicitly has an 'any' type`: el modo estricto estaba activo.

## Puntos clave

- TypeScript comprueba tipos al compilar y los borra; en ejecución no existen.
- Node 26 ejecuta `.ts` sin comprobar tipos: `tsc` es imprescindible en la CI.
- El tipado es estructural: cuenta la forma, no el nombre.
- `unknown` obliga a comprobar; `any` desactiva la comprobación.
- TypeScript 7 es nativo y unas 10 veces más rápido; desde la 6, `strict` está activo por defecto.

## Referencias

- Microsoft, [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/).
- Microsoft, [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/).
- TypeScript, [Type compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html).
- TypeScript, [Everyday types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html).
- Node.js, [Modules: TypeScript](https://nodejs.org/api/typescript.html).
