# Reglas propias de «Informática Básica»

Este curso es un **temario de informática** (conceptos, técnicas, lenguajes y plataformas) que se practica con preguntas de
repaso. No prepara un examen oficial: no tiene `fuentes/`, banco de examen ni simulacro. Hasta el 2026-12-08 se escribía
en la biblioteca `conocimiento` y se importaba; desde entonces **este curso es su única fuente** y la biblioteca está
archivada. Se escribe y se corrige aquí.

Estas reglas prevalecen sobre las del [AGENTS.md](../../AGENTS.md) raíz para este curso. Las generales que no se
contradicen (español de España, prohibido inventar, `PENDIENTE DE VERIFICAR` e «Investiga tú», material de terceros,
glosario, Git, journal) se siguen igual. La hoja de ruta está en [PLAN.md](PLAN.md).

## Rol y alcance

- Se escribe para quien aprende el tema por primera vez, con el rigor que exigiría un revisor sénior. El `nivel` del tema
  (`basico`, `intermedio`, `avanzado`) marca la profundidad.
- Los servicios de AWS y Azure como plataforma quedan fuera: tienen sus propios cursos en este repositorio. Solo se citan
  cuando un tema los necesite como ejemplo. Las herramientas de identidad (Keycloak, Microsoft Entra ID) sí entran.
- **Lenguajes de los ejemplos:** Java con Spring Boot como principal en arquitectura y *backend*; Python en datos, IA y
  *scripts*; JavaScript o TypeScript en *frontend*. Pseudocódigo o diagramas cuando el concepto no dependa del lenguaje.
  Un tema puede mostrar el ejemplo principal en un lenguaje y una variante en otro.
- **Fuentes primarias:** especificaciones, estándares y RFC; documentación oficial del lenguaje, la herramienta o la
  plataforma; y libros o artículos de referencia de los autores del concepto.
- **Versiones vigentes:** indica la versión a la que se refiere el contenido cuando importe («Python 3.12+»,
  «Kubernetes 1.30») y avisa de lo obsoleto o retirado. Los ejemplos de código se ejecutan antes de publicarlos.

## Estructura

```text
cursos/informatica-basica/curso.yaml                 Áreas (dominios) y pesos; «diagramas: editorial»
cursos/informatica-basica/modulos/NN-<slug>/          Un tema por módulo
  tema.yaml                                           Manifiesto del tema (ver abajo)
  NN-<leccion>/README.md                              Una carpeta por lección: teoría, ejemplos, errores y práctica
  repaso.yaml                                         Preguntas del tema (todas las lecciones)
  glosario.yaml                                       Glosario del tema; el del curso los une
cursos/informatica-basica/autores.yaml, autores/      Personas citadas, con su foto (licencia libre)
cursos/informatica-basica/planificados.yaml           Temas que se quieren escribir
cursos/informatica-basica/PLAN.md                     Hoja de ruta y estado de revisión de cada tema
```

`tema.yaml`:

| Campo | Qué es |
|---|---|
| `titulo`, `resumen` | Título y resumen de 2–4 líneas |
| `area` | Nombre de un dominio de `curso.yaml` (Fundamentos de programación, Arquitectura de software…) |
| `nivel` | `basico`, `intermedio` o `avanzado` |
| `requisitos` | Módulos (`NN-slug`) que conviene estudiar antes. Deben existir y no formar ciclos: el validador falla si no |
| `fuentes` | Hosts que pueden citar las preguntas. El validador exige que la `referencia` de cada pregunta pertenezca a ellos |
| `etiquetas` | Palabras clave del tema (opcional) |
| `estado` | `en-revision` mientras espera la revisión independiente. Se quita la línea al aprobarlo, y en `PLAN.md` pasa a 🟢 |

- **Tema nuevo:** toma el siguiente número libre (los números no se reutilizan: el progreso de lectura y los intentos se
  guardan por módulo), crea su carpeta, quítalo de `planificados.yaml`, añádelo a `PLAN.md` con 🔍 y ponle
  `estado: en-revision`.
- **Granularidad:** un tema se estudia en una o varias sesiones, de 3 a 8 lecciones. Si crece más, divídelo en varios
  temas enlazados por requisitos.

## Plantilla de lección (`NN-<leccion>/README.md`)

1. Título `# Nombre de la lección`.
2. `## Objetivos de aprendizaje`, como lista con ids `N.M`, donde N es el número de la lección. Las preguntas los citan
   en `tarea` y el validador comprueba que existen en su lección:

   ```markdown
   - **2.1** Explicar qué problema resuelve el patrón.
   - **2.2** Identificar cuándo no conviene usarlo.
   ```

3. Si la lección presenta varios elementos del mismo tipo (patrones, estilos, herramientas), un **recuadro de resumen**
   justo después de los objetivos: una cita (`>`) con una tabla de una fila por elemento que enlace a su apartado.
4. Cada objetivo con cuatro piezas: **definición** breve, **por qué existe** (el problema que resuelve), **ejemplo**
   (código o caso real) y **cuándo usarlo y cuándo no**, a ser posible como tabla «situación → opción».
5. Diagramas Mermaid donde aporten (ver abajo).
6. `## Puntos clave`: de 5 a 10 viñetas.
7. `## Referencias`.
8. Opcionales, en la misma página y por este orden: **ejemplos resueltos** de principio a fin, **errores comunes** con su
   corrección y una **práctica** guiada para hacer en local con su solución orientativa. Las prácticas se escriben
   comprobadas o, si no se han ejecutado, lo dicen al principio y piden anotar las diferencias.

## Preguntas de repaso (`repaso.yaml`)

El esquema y el formato por tipo son los del banco de repaso del [AGENTS.md](../../AGENTS.md) raíz, con estas
particularidades:

- `id`: `R<NN>-NNN`, con el número del módulo. Los ids no se renumeran ni se reutilizan: los intentos los guardan. Las
  preguntas nuevas toman el siguiente número libre.
- `dominio`: el id del área del tema en `curso.yaml`. `tarea`: el objetivo de la lección (`"2.1"`).
- `referencia`: https de una de las `fuentes` del tema.
- Van por lecciones y, dentro de cada una, de lo básico a lo complejo. Las de tipo `completar` van al final del fichero.
- Como orientación, de 8 a 15 preguntas por lección.
- **Leer código:** cualquier tipo con un `codigo` («¿qué imprime?», «¿qué línea falla?», «¿qué complejidad tiene?»). El
  código debe ser correcto y estar comprobado: ejecútalo antes de escribir la solución.
- **Completar:** los marcadores `[[n]]` del código y los `huecos` coinciden uno a uno y se numeran 1, 2, 3… La
  comparación quita los espacios de los extremos, reduce a uno los interiores y distingue mayúsculas salvo que el hueco
  declare `mayusculas: false`. Enumera en `respuestas` todas las variantes válidas (`x * x`, `x ** 2`). Huecos cortos y
  sin ambigüedad.

Calidad:

1. **Una idea por pregunta**, apoyada en algo que explica la teoría de la lección.
2. **Distractores plausibles:** errores que de verdad comete quien aprende el tema, no opciones absurdas.
3. **Sin pistas:** el enunciado no copia la respuesta y los distractores no usan absolutos («siempre», «nunca»); el
   validador avisa.
4. **Posiciones repartidas:** la respuesta correcta de opción única no puede estar en la misma letra en más del 40 % del
   banco; el validador falla.
5. **Explicaciones que enseñan:** la correcta explica *por qué*; cada distractor, por qué no lo es y qué sería en realidad.
6. **Sin «todas/ninguna de las anteriores»**; el validador falla.

## Autores

Las personas citadas en las lecciones tienen ficha en `autores.yaml` (formato en `schemas/autores.schema.json`). La
consola hace pulsable la primera aparición de su nombre en cada apartado y abre un modal con su foto, biografía y enlaces.

- `alias` recoge las formas **exactas** en que aparece en el texto (distingue mayúsculas).
- `bio`: de 2 a 4 frases neutras y verificables, con `fuente_bio`. Nada de datos personales ajenos a su obra.
- `enlaces`: solo perfiles oficiales que existan, con `https`.
- `foto`: **solo con licencia libre** (Wikimedia Commons: CC BY, CC BY-SA, CC0 o dominio público), de 320 px de ancho y
  menos de 400 kB, en `autores/<id>.jpg`, con su autor, licencia y página de origen. Sin licencia clara, sin foto: el
  modal muestra las iniciales. El repositorio es público.

## Glosario

Todo concepto clave del tema tiene su entrada en el `glosario.yaml` del módulo, con `categoria` `concepto`, `tecnica`
o `metrica` (`servicio` es para productos). Tras editarlo, ejecuta `python scripts/generar_glosario.py`.

## Diagramas: estilo editorial

Este curso no usa el estilo con emojis del resto del repositorio, sino el **editorial** (papel con retícula, paleta
apagada y un acento), que se activa con `diagramas: editorial` en `curso.yaml` y comprueba
`curso/diagramas_editorial.py`:

- **Tipos:** `flowchart` (el principal), `sequenceDiagram` (mensajes entre participantes), `stateDiagram-v2` (ciclos de
  vida), `erDiagram` (modelos de datos) y `classDiagram` (patrones y diseño orientado a objetos). Elige el que muestre el
  mecanismo.
- **Menos es más:** cada caja es una idea y cada flecha aporta información. Más de 9 cajas suele ser dos diagramas.
- **`flowchart`:** sin `classDef` ni `style`; etiquetas entre comillas y **sin emojis**, con `<b>…</b>` para el título y
  `<br/>` para una segunda línea. Cada nodo lleva una clase semántica (`class A,B tipo`): `idea`, `componente`, `capa`,
  `actor`, `dato`, `proceso`, `servicio`, `accion`, `aviso` o `decision`. El nodo o los dos nodos clave llevan además
  `class X foco` (máximo 2). Inclusión con `subgraph` anidados; relaciones débiles con `-.->`.
- **Sin URL con esquema** (`http://…`) dentro del diagrama: pon el enlace en `enlaces` del bloque `nodos`.
- **`sequenceDiagram`:** declara todos los participantes con `participant X as Nombre` (o `actor`).
- **Información de las cajas:** justo después del diagrama, un bloque ```` ```nodos ```` con **todas** las cajas
  (nodos y subgrupos, participantes, estados, entidades o clases), como en el resto del repositorio. `seccion` apunta a
  `NN-modulo/NN-leccion#ancla`.
- **Gráficas de crecimiento:** `![O(n²), cuadrática](curva:n2)`; ids `1`, `log`, `n`, `nlogn`, `n2`, `n3` y `2n`.
- Valida la sintaxis con `node tests/e2e/validar-mermaid.mjs cursos/informatica-basica/modulos/*/*/README.md`.

## Revisión

Cada tema nuevo o ampliado pasa una **revisión independiente** antes de quitarle `estado: en-revision`: errores
factuales contra las fuentes, código que no hace lo que dice y didáctica. Mientras tanto se publica, marcado en
`PLAN.md` con 🔍.
