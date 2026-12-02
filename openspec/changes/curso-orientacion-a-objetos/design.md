## Context

Primer curso del repositorio sin certificación detrás. La estructura (dominios, objetivos `N.M.K`, cobertura, bancos) se mantiene para que la consola y la CI sirvan sin cambios.

## Decisiones

### Niveles como dominios

Cada nivel es un dominio del manifiesto, con peso proporcional a su tamaño. Los módulos se numeran por nivel (`1x` Iniciación, `2x` Básico, `3x` Medio, `4x` Experto) para que el índice los agrupe y el orden sea el de estudio.

### Temario propio en `fuentes/`

No hay guía que transcribir. `fuentes/dominio-N.md` contiene el temario de cada nivel con el formato de las guías (`## Task Statement N.M`, `**N.M.K**`) para reutilizar `comprobar_cobertura.py`. Cada fichero empieza diciendo que es un temario propio, no una guía oficial.

### Dos lenguajes

- **Java:** la versión LTS vigente al empezar la etapa 1, comprobada en `openjdk.org`. Los ejemplos no usan funciones en vista previa.
- **Python:** la versión estable vigente, comprobada en `docs.python.org`, con anotaciones de tipos.
- Los ejemplos van en pestañas «Java | Python» con el mismo caso. Cuando un concepto no existe igual en los dos (sobrecarga, `interface` frente a `Protocol`, visibilidad), se dice y se explica la alternativa idiomática.
- Las preguntas `completar` llevan código de un solo lenguaje, indicado en `codigo.lenguaje`.

### Prácticas

Cada módulo tiene un `laboratorio.md` con ejercicios que se ejecutan en contenedores oficiales (`eclipse-temurin` y `python`) con etiqueta fija. La salida que se muestra es la obtenida al ejecutarlos. No hay coste ni cuentas en la nube.

### Profundidad por nivel

| Nivel | Lector | Profundidad |
|---|---|---|
| Iniciación | Sabe programar con variables, condiciones, bucles y funciones | Qué es un objeto y por qué; primeras clases |
| Básico | Ha hecho la iniciación | Los cuatro pilares con detalle, en los dos lenguajes |
| Medio | Escribe clases con soltura | Diseño: cuándo heredar, componer, inmutar, probar |
| Experto | Diseña sistemas OO | Subtipado, despacho, metaprogramación, modelado y límites del paradigma |

### Fuera de alcance

Frameworks (Spring, Django), persistencia y ORM, concurrencia (ya hay tema), lenguajes distintos de Java y Python salvo menciones breves de contraste (Smalltalk, C++, Kotlin).

## Riesgos

- **Volumen:** cuatro niveles en dos lenguajes es mucho contenido. Se mitiga por etapas, con revisión al cerrar cada una.
- **Material de terceros:** hay libros clásicos sobre el tema. Se citan como lectura recomendada, pero no se copian ejemplos ni ejercicios.
