# Por qué usar un gestor de contraseñas

## Lo que vas a aprender

- **1.1.1** Explicar qué problema resuelve un gestor de contraseñas.

## El problema

Tienes cuentas en el correo, el banco, las tiendas y muchas webs más. Nadie puede recordar una contraseña larga y distinta para cada una. Por eso se suele repetir la misma, y ahí está el peligro: si roban los datos de una sola web, quien los tenga probará esa contraseña en todas las demás.

## La solución

Un **gestor de contraseñas** las guarda todas en un sitio cifrado, la **caja fuerte**. Tú recuerdas una sola, la **contraseña maestra**, y el programa escribe las demás por ti.

```mermaid
flowchart LR
    T["🧑 <b>Tú</b><br/>recuerdas una"] -->|"abres con la maestra"| C["🔐 <b>Caja fuerte</b><br/>guarda las demás"]
    C --> A["📧 <b>Correo</b><br/>contraseña propia"]
    C --> B["🏦 <b>Banco</b><br/>contraseña propia"]
    C --> D["🛒 <b>Tienda</b><br/>contraseña propia"]
    class T accion
    class C servicio
    class A,B,D dato
```

```nodos
T:
  titulo: Tú
  texto: Solo tienes que recordar la contraseña maestra.
C:
  concepto: caja-fuerte
A:
  titulo: El correo
  texto: Es la cuenta más importante, porque con ella se recuperan las contraseñas de las demás.
B:
  titulo: El banco
  texto: Tiene su propia contraseña. Si roban la de otra web, aquí no sirve.
D:
  titulo: La tienda
  texto: Si le roban los datos, solo tienes que cambiar esta contraseña.
```

## Bitwarden y tu servidor

Este curso usa **Bitwarden**, que tiene extensión para el navegador, aplicación para el móvil y una página web. Los datos pueden estar en dos sitios:

| Dónde | Qué significa |
|---|---|
| En los servidores de Bitwarden | Creas la cuenta en su web y no mantienes nada |
| En un servidor propio (*autoalojado*) | Alguien de confianza lo mantiene, lo actualiza y hace las copias |

**Vaultwarden** es un servidor compatible, hecho por la comunidad, que se usa a menudo en la segunda opción. Las aplicaciones son las mismas, así que puedes ver los dos nombres.

## ¿Y si alguien entra en el servidor?

Los datos se cifran **en tu dispositivo**, antes de enviarse. El servidor guarda un contenido que no puede leer. Esto tiene una consecuencia importante: tampoco puede recuperar tu contraseña maestra si la olvidas.

## Para recordar

- Repetir la contraseña hace que un robo en una web afecte a todas.
- La caja fuerte guarda las contraseñas cifradas; tú recuerdas solo la maestra.
- Los datos se cifran en tu dispositivo: el servidor no puede leerlos.

## Para saber más

- Bitwarden, [Password Manager Overview](https://bitwarden.com/help/password-manager-overview/) (en inglés).
- [Vaultwarden](https://github.com/dani-garcia/vaultwarden) (en inglés).
