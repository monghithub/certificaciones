# Cambiar una contraseña débil o repetida

## Lo que vas a aprender

- **2.2.3** Cambiar una contraseña débil o repetida sin perder el acceso.

## Por cuáles empezar

No hace falta cambiarlas todas el mismo día. Sigue este orden:

1. **El correo:** con él se recuperan casi todas las demás.
2. **El banco** y las webs donde tengas una tarjeta.
3. **Las que repites** en varios sitios.
4. El resto, según vayas entrando en ellas.

## Cómo hacerlo sin quedarse fuera

El riesgo es cambiarla en la web y no guardarla en Bitwarden. Este orden lo evita:

```mermaid
flowchart LR
    A["🔑 <b>Entra</b><br/>con la actual"] --> B["🎲 <b>Genera</b><br/>una nueva"]
    B --> C["📝 <b>Cámbiala</b><br/>en la web"]
    C --> D["💾 <b>Actualiza</b><br/>en Bitwarden"]
    D --> E["✅ <b>Comprueba</b><br/>sal y vuelve a entrar"]
    class A,B,C,D accion
    class E servicio
```

```nodos
A:
  titulo: Entra con la actual
  texto: Rellénala desde Bitwarden y busca en tu perfil la opción de cambiar la contraseña.
B:
  concepto: generador
C:
  titulo: Cámbiala en la web
  texto: Escribe la actual y pega la nueva en las dos casillas.
D:
  titulo: Actualiza en Bitwarden
  texto: Acepta cuando te ofrezca actualizar el acceso. Si no lo ofrece, edita el elemento y pega la nueva.
E:
  titulo: Comprueba
  texto: Cierra la sesión de la web y vuelve a entrar rellenando.
```

Bitwarden detecta que la contraseña que has escrito es distinta de la guardada y te ofrece **actualizarla**. Si no lo hace, abre el elemento, pulsa **Editar**, pega la nueva y guarda.

> Hasta que compruebes que puedes entrar, no cierres la página. Si algo ha ido mal, busca la contraseña en el historial del generador.

## Para recordar

- Empieza por el correo y el banco.
- Genera, cambia, actualiza y comprueba, en ese orden.
- No cierres la web hasta haber actualizado Bitwarden.

## Para saber más

- Bitwarden, [Browser Extension](https://bitwarden.com/help/getting-started-browserext/) (en inglés).
- Bitwarden, [Autosave from Browser Extensions](https://bitwarden.com/help/autosave-from-browser-extensions/) (en inglés).
