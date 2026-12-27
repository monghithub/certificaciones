# La dirección te protege de las webs falsas

## Lo que vas a aprender

- **2.1.3** Usar la dirección guardada para detectar webs falsas.

## Cómo funciona el engaño

Recibes un mensaje: «Tu cuenta se va a bloquear, entra aquí». El enlace abre una página idéntica a la de tu banco, pero es una copia. Si escribes la contraseña, la reciben los estafadores. Esto se llama ***phishing***.

A simple vista es fácil caer. Bitwarden no se fija en el aspecto: **compara la dirección** de la página con la que guardaste.

```mermaid
flowchart TD
    A["🌐 <b>Abres una web</b><br/>que pide la contraseña"] --> B{"🔎 <b>¿Coincide</b><br/>la dirección?"}
    B -->|"sí"| C["✅ <b>Te ofrece</b><br/>tu acceso"]
    B -->|"no"| D["✋ <b>No lo ofrece</b><br/>para y comprueba"]
    class A proceso
    class B decision
    class C servicio
    class D aviso
```

```nodos
A:
  titulo: Abres una web
  texto: Puede ser la verdadera o una copia. El aspecto no sirve para distinguirlas.
B:
  concepto: coincidencia-de-direccion
C:
  titulo: Te ofrece tu acceso
  texto: La dirección es la que guardaste. Puedes rellenar.
D:
  titulo: No lo ofrece
  texto: Quizá sea una web falsa o una dirección nueva de la verdadera. Compruébalo antes de escribir nada.
```

## Qué hacer si no te ofrece el acceso

1. **No escribas la contraseña a mano.**
2. Mira la dirección letra a letra. `banco.example` y `banco.example.otra-web.example` no son la misma: cuenta el final del nombre.
3. Cierra la página y entra escribiendo tú la dirección, o desde el botón de abrir la web de tu elemento guardado.
4. Si es la web verdadera y ha cambiado de dirección, añade la nueva a tu elemento.

Si aun así pides rellenar, Bitwarden te avisa de que la dirección no coincide y te deja elegir. Ese aviso es el momento de parar.

> La coincidencia se hace por defecto con el **dominio base**. Por eso un acceso guardado en `www.tienda.example` también se ofrece en `cuenta.tienda.example`.

## Para recordar

- Bitwarden compara la dirección, no el aspecto.
- Si no te ofrece el acceso, para y comprueba la dirección.
- Entra escribiendo tú la dirección, no desde el enlace de un mensaje.

## Para saber más

- Bitwarden, [Using URIs](https://bitwarden.com/help/uri-match-detection/) (en inglés).
- Bitwarden, [Autofill from Browser Extension](https://bitwarden.com/help/auto-fill-browser/) (en inglés).
