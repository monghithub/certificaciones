# Componentes y props

## Objetivos de aprendizaje

- **1.1** Explicar el modelo de React: la interfaz como función del estado, renderizar y confirmar en el DOM.
- **1.2** Escribir componentes con JSX y props tipadas, con opcionales, valores por defecto y `children`.
- **1.3** Leer los errores que da `tsc` al usar mal un componente.
- **1.4** Explicar cómo reconcilia React y por qué una `key` por índice mezcla el estado al reordenar una lista.

Todo lo que se cita en este tema se ejecutó en un proyecto de laboratorio con **React 19.3.1**, **TypeScript 7.0.2**, **Vite 8.3.8**, **Vitest 5.1.1**, **@testing-library/react 16.3.3**, **@tanstack/react-query 5.108.2** y **babel-plugin-react-compiler 1.0.0**, sobre Node 22.22. Los comportamientos del navegador se comprobaron en Chromium 133 sin interfaz, controlado con Playwright. Lo propio del lenguaje (tipos estructurales, uniones, genéricos) está en el tema **TypeScript**.

## El modelo de React

Con el DOM a mano, el código dice **cómo** cambiar la página: «añade este `li`, quita esa clase». Con React se describe **qué** debe verse para un estado dado, y React calcula los cambios.

- Un **componente** es una función que recibe *props* y devuelve JSX. Su nombre empieza por mayúscula (`Tarjeta`), porque JSX trata las minúsculas como etiquetas HTML.
- Cuando cambia el estado, React vuelve a llamar a la función (**renderizar**), compara el resultado con el anterior (**reconciliar**) y aplica al DOM solo las diferencias (**confirmar**, *commit*).
- El renderizado debe ser **puro**: con las mismas props y el mismo estado, el mismo JSX, sin modificar nada de fuera. Los efectos secundarios van en manejadores de eventos o en efectos (lección 2).

```mermaid
flowchart LR
    D["<b>Disparador</b><br/>render inicial o setState"]
    R["<b>Renderizar</b><br/>llamar a los componentes"]
    C["<b>Reconciliar</b><br/>comparar con el árbol anterior"]
    M["<b>Confirmar</b><br/>aplicar los cambios al DOM"]
    P["<b>Pantalla</b><br/>el navegador pinta"]
    D --> R
    R --> C
    C --> M
    M --> P
    class D accion
    class R,C proceso
    class M componente
    class P dato
    class R,C foco
```

```nodos
D:
  titulo: Disparador
  texto: Un componente se renderiza la primera vez al montarse y después cada vez que cambia su estado o el de un antecesor.
  seccion: 45-react-con-typescript/02-estado-y-efectos#usestate
R:
  concepto: componente
C:
  concepto: reconciliacion
M:
  titulo: Confirmar
  texto: React toca el DOM solo donde el nuevo árbol difiere del anterior. Si el resultado es el mismo, no cambia nada en la página.
  enlaces:
    - texto: Render and Commit
      url: https://react.dev/learn/render-and-commit
P:
  titulo: Pintar
  texto: Tras confirmar, el navegador pinta. Los efectos de useEffect se ejecutan después, para no retrasar lo que se ve.
```

| Situación | Opción |
|---|---|
| Mostrar algo distinto según los datos | Cambiar el estado y devolver otro JSX, no tocar el DOM |
| Hablar con algo de fuera (servidor, temporizador, `document.title`) | Un manejador de eventos o un efecto, nunca durante el renderizado |
| Un valor que se calcula a partir de props | Calcularlo en el cuerpo del componente |

## JSX y props tipadas

JSX se parece a HTML pero es JavaScript: `className` en lugar de `class`, llaves `{}` para expresiones, y un único elemento raíz (o un fragmento `<>…</>`). En un fichero `.tsx`, TypeScript comprueba cada uso de un componente contra el tipo de sus props.

```tsx
import type { ReactNode } from "react";

type TarjetaProps = {
  titulo: string;
  precio: number;
  destacada?: boolean;
  children?: ReactNode;
};

export function Tarjeta({ titulo, precio, destacada = false, children }: TarjetaProps) {
  return (
    <article className={destacada ? "destacada" : undefined}>
      <h2>{titulo}</h2>
      <p>{precio.toFixed(2)} €</p>
      {children}
    </article>
  );
}
```

- Las props son **un objeto**; la desestructuración da nombre a cada una y permite valores por defecto (`destacada = false`).
- Una prop opcional se marca con `?`. Sin valor por defecto, dentro del componente su tipo incluye `undefined`.
- `children` es lo que se escribe entre la etiqueta de apertura y la de cierre. Se tipa como `ReactNode`, que admite texto, elementos, `null` y listas.
- Las props son de **solo lectura**: un componente no cambia las que recibe; si algo cambia, es estado.

La guía de TypeScript de React tipa las props con un `type` o una `interface` que se pone a la desestructuración. Las dos formas sirven igual para esto; lo que importa es que el tipo diga qué es obligatorio y qué no.

## Los errores de tsc

Vite quita los tipos sin comprobarlos (lección 5), así que es `tsc --noEmit` quien detecta un mal uso. En el laboratorio, estos tres usos de `Tarjeta`:

```tsx
<Tarjeta titulo="Libro" precio="12" />
<Tarjeta precio={12} />
<Tarjeta titulo="Libro" precio={12} destacda />
```

dieron, con TypeScript 7.0.2:

```text
error TS2322: Type 'string' is not assignable to type 'number'.
error TS2741: Property 'titulo' is missing in type '{ precio: number; }' but required in type 'TarjetaProps'.
error TS2322: Type '{ titulo: string; precio: number; destacda: true; }' is not assignable
  to type 'IntrinsicAttributes & TarjetaProps'.
  Property 'destacda' does not exist on type 'IntrinsicAttributes & TarjetaProps'. Did you mean 'destacada'?
```

| Código | Qué significa en un componente |
|---|---|
| `TS2322` sobre una prop | El valor tiene otro tipo: `"12"` es una cadena, la prop pide `number` |
| `TS2741` | Falta una prop obligatoria |
| `TS2322` con «does not exist on type» | Prop que el componente no declara; a menudo, una errata |

`destacda`, sin valor, equivale a `destacda={true}`. Sin TypeScript, la errata pasaría en silencio y la tarjeta nunca saldría destacada.

## Reconciliación y keys

Para decidir qué conservar, React identifica cada componente por **su tipo y su posición** en el árbol. Mientras el mismo tipo siga en la misma posición, conserva su estado y su nodo del DOM, aunque cambien las props.

En una lista generada con `map`, la posición no basta: si la lista se reordena, cada posición pasa a tener otro elemento. Por eso cada elemento lleva una **`key`**, que le da una identidad estable entre renderizados. Debe ser única entre hermanos y salir de los datos (un id de la base de datos, por ejemplo), no del orden.

El laboratorio tiene una lista de tareas con un campo de texto **no controlado** en cada fila (el texto vive en el DOM, no en el estado de React) y un botón que invierte el orden. Se escribió «sin gluten» junto a «Comprar pan» y se pulsó **Invertir**, en Chromium:

```tsx
{tareas.map((t, i) => (
  <li key={porIndice ? i : t.id}>
    <label>{t.texto} <input /></label>
  </li>
))}
```

| `key` | Resultado tras invertir |
|---|---|
| Índice `i` | `Pagar la luz = "sin gluten"`, `Llamar al médico = ""`, `Comprar pan = ""` |
| `t.id` | `Pagar la luz = ""`, `Llamar al médico = ""`, `Comprar pan = "sin gluten"` |

Con la key por índice, el `li` con key 0 sigue siendo el primero: React reutiliza su `input` (con su texto) y solo cambia la etiqueta. La nota acaba en la tarea equivocada **sin ningún error ni aviso**. Con el id, React mueve el nodo entero y el texto viaja con su tarea. Lo mismo pasa con el estado de un componente hijo (un `useState` dentro de cada fila).

```mermaid
flowchart TB
    subgraph I["<b>key = índice</b>"]
        I0["<b>key 0</b><br/>antes Comprar pan, ahora Pagar la luz"]
        IN["<b>input reutilizado</b><br/>conserva sin gluten"]
    end
    subgraph K["<b>key = id</b>"]
        K1["<b>key 1</b><br/>Comprar pan, ahora al final"]
        KN["<b>input movido</b><br/>sin gluten viaja con su tarea"]
    end
    I0 --> IN
    K1 --> KN
    class I,K capa
    class I0,K1 dato
    class IN aviso
    class KN componente
    class IN,KN foco
```

```nodos
I:
  titulo: Key por índice
  texto: La key describe la posición, no el elemento. Al reordenar, cada key pasa a otro dato y React reutiliza el nodo equivocado.
I0:
  concepto: key
IN:
  titulo: Estado en el sitio equivocado
  texto: El texto del input no controlado y el useState de un hijo se quedan en la posición, no con la tarea.
K:
  titulo: Key estable
  texto: Un id que sale de los datos identifica al elemento aunque cambie de posición.
K1:
  concepto: reconciliacion
KN:
  titulo: Nodo movido
  texto: React mueve el li existente a su nueva posición; el input y su texto viajan con él.
  seccion: 45-react-con-typescript/01-componentes-y-props#reconciliación-y-keys
```

| Situación | `key` |
|---|---|
| Datos con id (de la base de datos, un UUID) | El id |
| Lista que se reordena, se filtra o admite inserciones | Nunca el índice: un id estable |
| Lista fija, que no cambia de orden y cuyas filas no tienen estado | El índice funciona, aunque un id sigue siendo mejor |
| Generar la key con `Math.random()` en el render | No: cambia en cada render y React recrea todas las filas |

Si falta la `key`, React avisa en la consola en desarrollo y usa el índice, con el mismo problema. Una `key` distinta también sirve para **reiniciar** a propósito un componente: `<Perfil key={usuarioId} />` lo desmonta y lo monta de nuevo con estado limpio al cambiar de usuario.

## Puntos clave

- Un componente es una función pura que recibe props y devuelve JSX; React renderiza, reconcilia y confirma solo las diferencias en el DOM.
- Las props se tipan con un `type` o `interface`: opcionales con `?`, valores por defecto en la desestructuración y `children` como `ReactNode`.
- `tsc --noEmit` detecta la prop con otro tipo (TS2322), la prop que falta (TS2741) y la errata en el nombre de una prop.
- React identifica a cada componente por su tipo, su posición y su `key`; mientras no cambien, conserva su estado.
- La `key` por índice dejó la nota «sin gluten» en «Pagar la luz» al invertir la lista; con el id, la nota siguió en «Comprar pan».
- Una `key` nueva reinicia el componente: sirve para limpiar el estado al cambiar de entidad.

## Referencias

- React, [Your First Component](https://react.dev/learn/your-first-component), [Writing Markup with JSX](https://react.dev/learn/writing-markup-with-jsx) y [Passing Props to a Component](https://react.dev/learn/passing-props-to-a-component).
- React, [Render and Commit](https://react.dev/learn/render-and-commit) y [Keeping Components Pure](https://react.dev/learn/keeping-components-pure).
- React, [Rendering Lists](https://react.dev/learn/rendering-lists) y [Preserving and Resetting State](https://react.dev/learn/preserving-and-resetting-state).
- React, [Using TypeScript](https://react.dev/learn/typescript).
- TypeScript, [JSX](https://www.typescriptlang.org/docs/handbook/jsx.html).
