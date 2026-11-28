# Qué es una plataforma

## Objetivos de aprendizaje

- **1.1** Explicar el problema que resuelve la ingeniería de plataformas.
- **1.2** Definir una plataforma y sus atributos según la CNCF.
- **1.3** Reconocer las capacidades que puede ofrecer.
- **1.4** Decidir cuándo conviene y cuándo no.

## El problema

«Quien lo construye lo opera» dio autonomía a los equipos, pero también una larga lista de cosas que dominar: contenedores, Kubernetes, redes, secretos, observabilidad, seguridad. Esa **carga cognitiva** frena. Y cada equipo acaba resolviendo lo mismo a su manera.

La **ingeniería de plataformas** planifica y ofrece plataformas internas para que los equipos consigan lo que necesitan **en autoservicio**.

## Definición y atributos

El libro blanco de la CNCF define una plataforma como una **colección integrada de capacidades**, definida y presentada según las necesidades de sus usuarios. Sus atributos:

| Atributo | Qué significa |
|---|---|
| Plataforma como producto | Se diseña según lo que necesitan sus usuarios |
| Experiencia de usuario | Interfaces coherentes |
| Documentación e incorporación | Fácil de empezar |
| Autoservicio | Sin esperar a otro equipo |
| Menos carga cognitiva | Esconde complejidad |
| Opcional y componible | Se usa lo que hace falta |
| Segura por defecto | El camino fácil es el seguro |

```mermaid
flowchart LR
    E["<b>Equipos de producto</b>"]
    subgraph P["<b>Plataforma interna</b>"]
        I["<b>Interfaces</b><br/>portal, API, plantillas"]
        C["<b>Capacidades</b><br/>entrega, datos, observabilidad"]
    end
    N["<b>Infraestructura y servicios</b>"]
    E --> I
    I --> C
    C --> N
    class E actor
    class P capa
    class I componente
    class C servicio
    class N servicio
    class I foco
```

```nodos
E:
  titulo: Equipos de producto
  texto: Son los clientes de la plataforma.
P:
  concepto: plataforma-interna
I:
  titulo: Interfaces
  texto: El portal, las API, la línea de órdenes, la documentación y las plantillas.
C:
  titulo: Capacidades
  texto: Lo que ofrece la plataforma, propio o de terceros, integrado.
N:
  titulo: Infraestructura y servicios
  texto: La nube, el centro de datos o servicios gestionados.
```

## Capacidades

El libro blanco recoge, entre otras: portales web, API, plantillas y documentación de caminos recomendados, automatización de construcción y entrega, entornos de desarrollo, observabilidad, servicios de infraestructura, datos y mensajería, identidad y secretos, seguridad y almacén de artefactos.

No hay que ofrecerlas todas: se empieza por lo que más duele.

| Situación | ¿Plataforma interna? |
|---|---|
| Muchos equipos repiten el mismo trabajo | Sí |
| Hay requisitos comunes de seguridad | Sí |
| Un solo equipo pequeño | No: usa servicios gestionados |
| Nadie puede dedicarse a mantenerla | No todavía: documenta y estandariza primero |

## Puntos clave

- Reduce la carga cognitiva y el trabajo repetido.
- Una plataforma es una colección integrada de capacidades pensada para sus usuarios.
- Autoservicio, opcional, componible y segura por defecto.
- Se empieza por lo que más duele.

## Referencias

- CNCF, [libro blanco de plataformas](https://tag-app-delivery.cncf.io/whitepapers/platforms/).
