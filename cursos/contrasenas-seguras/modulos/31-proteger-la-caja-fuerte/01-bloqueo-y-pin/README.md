# Bloqueo automático y PIN

## Lo que vas a aprender

- **3.1.1** Configurar el bloqueo automático y el PIN.

## Bloquear no es cerrar sesión

| | Bloquear | Cerrar sesión |
|---|---|---|
| Los datos cifrados | Siguen en el dispositivo | Se quitan del dispositivo |
| Para volver | Contraseña maestra, PIN o huella | Correo, contraseña maestra y segundo paso, si lo tienes |
| Cuándo conviene | En tu ordenador, cada día | En un ordenador que no es tuyo |

## Que se bloquee sola

En **Ajustes → Seguridad de la cuenta** hay dos opciones:

- **Tiempo de espera:** cuánto puede pasar sin que uses Bitwarden. Para un ordenador personal, 15 minutos es un buen equilibrio.
- **Acción de tiempo de espera:** elige **Bloquear**.

El tiempo cuenta desde la última vez que usaste **Bitwarden**, no el ordenador. Si te levantas, bloquea también la pantalla del equipo.

## Un PIN para el día a día

En la misma pantalla puedes activar **Desbloquear con PIN**. Es cómodo, pero más débil que la contraseña maestra. Para usarlo bien:

- Que tenga **más de cuatro** caracteres y no sea una fecha. Puede llevar letras.
- Deja activada la opción de pedir la **contraseña maestra al reiniciar el navegador**. Es más seguro y, además, evita que la olvides.
- Tras **cinco** intentos fallidos se cierra la sesión. Tendrás que entrar con la contraseña maestra.

> En Edge, cerrar la ventana puede no contar como reinicio, porque el navegador sigue funcionando en segundo plano.

## Para recordar

- Bloquear es para el día a día; cerrar sesión, para equipos ajenos.
- 15 minutos y acción Bloquear.
- El PIN es una comodidad: no sustituye a la contraseña maestra.

## Para saber más

- Bitwarden, [Session Timeout](https://bitwarden.com/help/vault-timeout/) (en inglés).
- Bitwarden, [Unlock with PIN](https://bitwarden.com/help/unlock-with-pin/) (en inglés).
- Bitwarden, [Understand Log In vs. Unlock](https://bitwarden.com/help/understand-log-in-vs-unlock/) (en inglés).
