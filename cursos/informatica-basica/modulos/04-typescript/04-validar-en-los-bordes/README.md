# Validar en los bordes

## Objetivos de aprendizaje

- **4.1** Explicar por qué los tipos no protegen de los datos externos.
- **4.2** Validar datos con un esquema de Zod.
- **4.3** Deducir el tipo estático del esquema con `z.infer`.

## El problema

Los tipos se borran al ejecutar. Cuando los datos llegan de fuera (una petición HTTP, un fichero, una variable de entorno, `localStorage`), el compilador **no puede saber** qué contienen. `JSON.parse` devuelve `any`, y una anotación no cambia nada:

```typescript
const desdeRed: Producto = JSON.parse('{"id": "uno", "nombre": 3}');
console.log(typeof desdeRed.id, desdeRed.precio);   // string undefined
```

Compila sin errores y, al ejecutar, `id` es un texto y `precio` no existe. El tipo **miente**, y el fallo aparecerá lejos de su origen.

La regla: **valida en los bordes**. Todo dato que entra al sistema se comprueba una vez al llegar; a partir de ahí, los tipos son fiables.

## Zod

**Zod** define un **esquema** que se comprueba al ejecutar:

```typescript
import { z } from "zod";

const NuevoProductoSchema = z.object({
  nombre: z.string().trim().min(1, "el nombre no puede estar vacío"),
  precio: z.number().positive(),
  etiquetas: z.array(z.string()).default([]),
});

type NuevoProducto = z.infer<typeof NuevoProductoSchema>;
```

`z.infer` **deduce el tipo** del esquema: hay una sola definición, y el tipo y la validación no se pueden desincronizar.

Dos formas de validar, probadas con Zod 4.6:

```typescript
NuevoProductoSchema.parse({ nombre: "  libro ", precio: 20 });
// → { nombre: 'libro', precio: 20, etiquetas: [] }   (recorta, y aplica el valor por defecto)

const r = NuevoProductoSchema.safeParse({ nombre: "   ", precio: -1 });
if (!r.success) r.error.issues.map((i) => `${i.path.join(".")}: ${i.message}`);
// → [ 'nombre: el nombre no puede estar vacío', 'precio: Too small: expected number to be >0' ]
```

- `parse` devuelve el dato validado (y transformado) o **lanza** un error.
- `safeParse` devuelve `{ success, data }` o `{ success, error }`, **sin lanzar**: cómodo para responder un 400 con todos los problemas.

Es el equivalente de Pydantic en Python o de Bean Validation en Java. Otras bibliotecas parecidas son Valibot o ArkType.

## Dónde validar

| Borde | Qué validar |
|---|---|
| Cuerpo y parámetros de una petición | Con el esquema, antes de llegar a la lógica |
| Respuesta de una API externa | Su forma, porque puede cambiar sin avisar |
| Variables de entorno | Al arrancar, para fallar pronto |
| Datos guardados en el navegador | Al leerlos, porque pueden ser de una versión antigua |

Dentro del sistema, entre funciones propias, los tipos del compilador bastan.

```mermaid
flowchart LR
    subgraph FUERA["<b>Fuera: datos sin tipo</b>"]
        REQ["<b>Petición HTTP</b>"]
        API["<b>API externa</b>"]
        ENV["<b>Variables de entorno</b>"]
        LS["<b>Almacenamiento<br/>del navegador</b>"]
    end
    Z{"<b>Esquema Zod</b><br/>valida en el borde"}
    subgraph DENTRO["<b>Dentro: tipos del compilador</b>"]
        LOG["<b>Lógica</b><br/>funciones propias"]
    end
    ERR["<b>Error claro</b><br/>al principio"]
    REQ --> Z
    API --> Z
    ENV --> Z
    LS --> Z
    Z -->|"válido: datos tipados"| LOG
    Z -->|"inválido"| ERR
    class REQ,API,ENV,LS dato
    class Z decision
    class LOG idea
    class ERR aviso
    class Z foco
```

```nodos
FUERA:
  titulo: Fuera del programa
  texto: Los tipos de TypeScript se borran al compilar, así que no protegen lo que llega de fuera.
  seccion: 04-typescript/01-que-es-typescript#tipos-que-se-borran
REQ:
  titulo: Cuerpo y parámetros
  texto: Se validan con el esquema antes de llegar a la lógica.
API:
  titulo: Respuesta de una API externa
  texto: Su forma puede cambiar sin avisar.
ENV:
  titulo: Variables de entorno
  texto: Se validan al arrancar, para fallar pronto.
LS:
  titulo: Datos del navegador
  texto: Pueden venir de una versión antigua de la aplicación.
Z:
  concepto: zod
DENTRO:
  titulo: Dentro del sistema
  texto: Entre funciones propias, los tipos del compilador bastan.
LOG:
  titulo: Lógica
  texto: Trabaja con datos cuya forma ya está garantizada, así que no repite comprobaciones.
ERR:
  titulo: Error claro
  texto: Un dato con la forma equivocada se rechaza en el borde, no a mitad de la lógica.
```

## Puntos clave

- Los tipos no comprueban nada al ejecutar; `JSON.parse` devuelve `any`.
- Valida todo dato externo al entrar; dentro, confía en los tipos.
- Zod define un esquema que valida y transforma; `z.infer` deduce el tipo de él.
- `parse` lanza el error; `safeParse` lo devuelve junto con todos los problemas.

## Referencias

- Zod, [Intro](https://zod.dev/) y [Basic usage](https://zod.dev/basics).
- Zod, [Defining schemas](https://zod.dev/api).
