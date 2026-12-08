# Probar y construir

## Objetivos de aprendizaje

- **5.1** Probar componentes con Vitest, jsdom y Testing Library, buscando los elementos como los encuentra una persona.
- **5.2** Simular la interacción con user-event y esperar a lo asíncrono sin avisos de `act`.
- **5.3** Usar las consultas por rol para comprobar a la vez el comportamiento y la accesibilidad.
- **5.4** Construir con Vite sabiendo que no comprueba tipos, y montar la comprobación completa: `tsc`, pruebas, *build* y navegador real.

Las ideas generales sobre qué probar y la pirámide de pruebas están en el tema **Pruebas**. Versiones de esta lección: Vitest 5.1.1, jsdom 31.0.1, @testing-library/react 16.3.3, @testing-library/user-event 14.6.13 y @testing-library/jest-dom 8.0.0.

## Vitest y Testing Library

**Vitest** reutiliza la configuración de Vite (los mismos *plugins*, las mismas transformaciones de TSX), así que no hace falta otra cadena de compilación para las pruebas. Con el entorno **jsdom**, simula el DOM del navegador dentro de Node.

```ts
// vite.config.ts
export default defineConfig({
  plugins: [react()],
  test: {
    environment: "jsdom",
    globals: true,
    setupFiles: ["./tests/setup.ts"],   // import "@testing-library/jest-dom/vitest"
  },
});
```

**Testing Library** propone probar la interfaz como la usa una persona: buscar un botón por lo que dice, no por su clase CSS ni por el nombre de su estado interno. Su principio guía: cuanto más se parezcan las pruebas a la forma en que se usa el software, más confianza dan. Las consultas, por orden de preferencia:

| Consulta | Encuentra por | Cuándo |
|---|---|---|
| `getByRole` | Rol ARIA y nombre accesible | Casi siempre: botones, enlaces, campos, encabezados |
| `getByLabelText` | La etiqueta de un campo | Campos de formulario |
| `getByPlaceholderText`, `getByText`, `getByDisplayValue` | Texto visible | Contenido no interactivo |
| `getByAltText`, `getByTitle` | Atributos | Imágenes y casos concretos |
| `getByTestId` | `data-testid` | Último recurso, cuando no hay forma accesible |

Cada consulta tiene tres variantes:

| Variante | Si no lo encuentra | Para qué |
|---|---|---|
| `getBy…` | Lanza un error | Lo que debe estar ya |
| `queryBy…` | Devuelve `null` | Comprobar que algo **no** está |
| `findBy…` | Espera (1 s por defecto) y después lanza | Lo que aparece tras algo asíncrono |

## user-event y lo asíncrono

`user-event` simula la interacción completa: al escribir, cada tecla produce `keydown`, `keypress`, `input` y `keyup`, y el foco se mueve como en un navegador. `fireEvent` solo dispara el evento que se le pide. La documentación recomienda `user-event` y crear la sesión con `userEvent.setup()` antes de renderizar.

```tsx
test("con etiqueta accesible se encuentra por rol y nombre", async () => {
  const onBorrar = vi.fn();
  render(<BotonBorrar etiqueta="Borrar tarea" onBorrar={onBorrar} />);
  await userEvent.setup().click(screen.getByRole("button", { name: "Borrar tarea" }));
  expect(onBorrar).toHaveBeenCalledTimes(1);
});
```

Las actualizaciones de estado que ocurren **después** de que la prueba deja de esperar (una promesa que se resuelve más tarde) provocan el aviso de React:

```text
An update to Buscador inside a test was not wrapped in act(...).
```

En el laboratorio apareció al esperar con un `setTimeout` suelto a que llegaran las respuestas del buscador. Se quitó esperando dentro de `act` o, mejor, con una consulta que espera: `await screen.findByRole("list", { name: "resultados" })`. Testing Library ya envuelve en `act` sus `render`, sus eventos y sus esperas.

| Situación | Opción |
|---|---|
| Hacer clic o escribir | `const user = userEvent.setup()` y `await user.click(…)`, `await user.type(…)` |
| Esperar a que aparezca algo | `await screen.findBy…` |
| Esperar a que se cumpla una condición | `await waitFor(() => expect(…))` |
| Comprobar que algo desapareció | `expect(screen.queryBy…).not.toBeInTheDocument()` |
| Peticiones a la red | Sustituir `fetch` (con `vi.stubGlobal` o un servidor simulado), nunca la API real |

## Consultas por rol y accesibilidad

Un botón que solo tiene un icono no tiene **nombre accesible**: un lector de pantalla anuncia «botón», sin más. La consulta por rol lo detecta, porque busca por el mismo nombre que usa la tecnología de apoyo:

```tsx
export function BotonBorrar({ etiqueta, onBorrar }: { etiqueta?: string; onBorrar: () => void }) {
  return (
    <button onClick={onBorrar} aria-label={etiqueta}>
      <svg aria-hidden="true" width="16" height="16">…</svg>
    </button>
  );
}
```

Con `etiqueta`, la prueba de arriba pasó. Sin ella, `screen.getByRole("button", { name: "Borrar tarea" })` falló así:

```text
TestingLibraryElementError: Unable to find an accessible element with the role "button" and name "Borrar tarea"

Here are the accessible roles:

  button:

  Name "":
  <button />
```

La prueba **falla por un defecto de accesibilidad real**, y el mensaje lista los roles y nombres que sí hay. Con `getByTestId` o `container.querySelector("button")`, la prueba habría pasado con el botón inaccesible.

```mermaid
flowchart LR
    B["<b>button con svg</b><br/>aria-hidden en el icono"]
    N{"<b>¿Nombre accesible?</b><br/>texto, label o aria-label"}
    OK["<b>getByRole encuentra</b><br/>name Borrar tarea"]
    KO["<b>getByRole falla</b><br/>Name vacío"]
    B --> N
    N -->|sí| OK
    N -->|no| KO
    class B componente
    class N decision
    class OK accion
    class KO aviso
    class N,KO foco
```

```nodos
B:
  titulo: Botón de icono
  texto: El svg lleva aria-hidden para que no se anuncie como imagen; el nombre tiene que venir de otro sitio.
N:
  concepto: nombre-accesible
OK:
  concepto: testing-library
KO:
  titulo: La prueba falla
  texto: El mensaje lista los roles presentes y el nombre vacío. Es el mismo problema que tendría una persona con lector de pantalla.
  enlaces:
    - texto: aria-label en MDN
      url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-label
```

Las consultas por rol también hacen las pruebas más robustas: cambiar una clase CSS o reorganizar los `div` no las rompe; cambiar el texto visible o el rol, sí, y eso es un cambio que el usuario nota.

## Vite, el build y la comprobación completa

**Vite** sirve en desarrollo los módulos ES nativos al navegador, transformando cada fichero bajo demanda, con recarga en caliente. `vite build` empaqueta y minimiza para producción. Para TypeScript, **solo quita los tipos**: no los comprueba. En el laboratorio, con `const roto: number = "no soy un número"` añadido a `main.tsx`:

```text
$ npx vite build
dist/assets/index-ChiHyA6X.js  221.30 kB │ gzip: 69.35 kB
✓ built in 73ms                                         (código de salida 0)

$ npx tsc --noEmit
src/main.tsx(17,7): error TS2322: Type 'string' is not assignable to type 'number'.
```

Por eso la plantilla `react-ts` de create-vite 9.3.4 define `"build": "tsc -b && vite build"`, y el laboratorio, `"build": "tsc --noEmit && vite build"`: si `tsc` falla, no se construye. Sin errores, el *build* del laboratorio (React 19.3.1 y los componentes del tema) fueron 18 módulos y un JavaScript de 221,26 kB, 69,33 kB comprimido con gzip. `vite preview` sirve esa carpeta `dist` para probarla en local; no es un servidor de producción.

Lo que jsdom no simula (diseño, foco real, peticiones de red de verdad, un navegador concreto) se comprueba en un **navegador real**. Las cifras de las lecciones 1 a 3 (keys, StrictMode, condición de carrera) salieron de Chromium 133 sin interfaz, dirigido con playwright-core 1.65.1, con los mismos localizadores por rol:

```js
await page.goto(`${base}/?demo=buscador&cancelar=1`);
await page.getByRole("textbox", { name: "Buscar" }).pressSequentially("re", { delay: 50 });
const final = await page.locator("li").allTextContents();
```

El laboratorio usó un Chromium ya instalado (indicado con `executablePath`) y no el que descarga Playwright para su versión; en un proyecto real se usa `@playwright/test` con `npx playwright install`.

```mermaid
flowchart LR
    T["<b>tsc --noEmit</b><br/>tipos"]
    V["<b>vitest run</b><br/>componentes en jsdom"]
    B["<b>vite build</b><br/>empaquetar"]
    P["<b>Playwright</b><br/>navegador real"]
    T --> V
    V --> B
    B --> P
    class T,V,B proceso
    class P servicio
    class T,P foco
```

```nodos
T:
  titulo: Comprobar tipos
  texto: Vite no lo hace. Es lo que detecta la prop mal tipada o la acción del reductor sin datos.
  seccion: 45-react-con-typescript/01-componentes-y-props#los-errores-de-tsc
V:
  concepto: vitest
B:
  concepto: vite
P:
  titulo: Playwright
  texto: Pruebas de extremo a extremo en Chromium, Firefox y WebKit, con localizadores por rol como los de Testing Library.
  enlaces:
    - texto: Locators
      url: https://playwright.dev/docs/locators
```

| Situación | Opción |
|---|---|
| Lógica pura (un reductor, un cálculo) | Prueba unitaria con Vitest, sin renderizar |
| Comportamiento de un componente | Vitest con jsdom y Testing Library, consultas por rol |
| Flujo completo, CSS, varias páginas, navegadores concretos | Playwright contra el *build* |
| Errores de tipos | `tsc --noEmit` en el *script* de *build* y en la CI |

## Puntos clave

- Vitest reutiliza la configuración de Vite y, con jsdom, prueba componentes en Node.
- Las consultas se eligen por prioridad: rol y nombre primero, `data-testid` como último recurso.
- `getBy` falla si no está, `queryBy` devuelve `null` y `findBy` espera; los avisos de `act` se quitan esperando con `findBy` o `waitFor`.
- `user-event` simula la interacción completa y es la opción recomendada frente a `fireEvent`.
- El botón sin `aria-label` hizo fallar `getByRole("button", { name: "Borrar tarea" })` con `Name ""`: la prueba detectó un defecto de accesibilidad.
- `vite build` terminó con éxito con un error de tipos que `tsc --noEmit` sí detectó; el *build* comprueba tipos solo si se encadena `tsc`.
- La comprobación completa encadena `tsc`, pruebas de componentes, *build* y pruebas en un navegador real.

## Referencias

- Vitest, [Getting Started](https://vitest.dev/guide/) y [Test Environment](https://vitest.dev/guide/environment).
- Testing Library, [Guiding Principles](https://testing-library.com/docs/guiding-principles), [About Queries](https://testing-library.com/docs/queries/about), [ByRole](https://testing-library.com/docs/queries/byrole), [React Testing Library](https://testing-library.com/docs/react-testing-library/intro) y [user-event](https://testing-library.com/docs/user-event/intro).
- MDN, [Accessible name](https://developer.mozilla.org/en-US/docs/Glossary/Accessible_name) y [aria-label](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-label).
- Vite, [Getting Started](https://vite.dev/guide/), [Features: TypeScript](https://vite.dev/guide/features) y [Building for Production](https://vite.dev/guide/build).
- Playwright, [Locators](https://playwright.dev/docs/locators).
