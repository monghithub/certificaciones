## Context

La consola corre en un contenedor sin root, con sistema de ficheros de solo lectura y sin capacidades, pensado para uso personal o de un grupo pequeño. Ejecutar el código del usuario dentro de ese proceso no es aceptable: un bucle infinito o una llamada al sistema afectarían a la consola y a sus datos.

## Goals / Non-Goals

**Goals:**

- Ejecutar soluciones en Python y JavaScript (los lenguajes de los primeros temas previsibles), ampliables a otros.
- Que un código malicioso o defectuoso no pueda leer los datos de la consola, salir a la red ni dejarla sin servicio.
- Que la corrección sea la misma en la consola y en el validador.

**Non-Goals:**

- Entornos de desarrollo completos, dependencias de terceros instalables o ejecución de varios ficheros.

## Decisions

Hay que elegir dónde se ejecuta el código. **Esta decisión queda abierta para la revisión humana.**

| Opción | Cómo funciona | A favor | En contra |
|---|---|---|---|
| A. En el navegador | Python con Pyodide (WebAssembly) y JavaScript en un *Web Worker*; las pruebas corren en el cliente | El servidor nunca ejecuta código ajeno; sin infraestructura nueva | El usuario puede falsear el resultado (la nota es orientativa); Pyodide pesa unos 10 MB; la CSP necesita `wasm-unsafe-eval`; un lenguaje nuevo implica otro *runtime* |
| B. Contenedor ejecutor propio | Un servicio `ejecutor` en Docker Compose: sin red, con sistema de ficheros de solo lectura, límites de CPU, memoria, procesos y tiempo, y un contenedor efímero por ejecución | Corrección fiable en el servidor; un lenguaje nuevo es una imagen nueva | Necesita acceso al *socket* de Docker o un *runtime* como gVisor, que hay que aislar con cuidado; más operación |
| C. Juez externo autoalojado (por ejemplo, Judge0) | La consola envía el código a un servicio especializado | Muchos lenguajes resueltos; límites ya implementados | Otro sistema que mantener, con su base de datos y sus colas; dependencia grande para una consola personal |

**Recomendación:** empezar por **A** para Python y JavaScript. Encaja con el uso personal, no añade superficie de ataque al servidor y se puede implementar por etapas. Si más adelante la nota tiene que ser fiable (por ejemplo, para un grupo), se añade **B** detrás de la misma interfaz de corrección.

Formato propuesto del ejercicio (común a todas las opciones):

```yaml
- id: L03-010
  tipo: ejecutar
  dificultad: media
  enunciado: Escribe `es_palindromo(texto)`, que ignore mayúsculas y espacios.
  codigo:
    lenguaje: python
    fuente: |
      def es_palindromo(texto):
          ...
  pruebas:
    - {entrada: "es_palindromo('Anita lava la tina')", esperado: "True", visible: true}
    - {entrada: "es_palindromo('abc')", esperado: "False", visible: false}
  solucion: |
    def es_palindromo(texto):
        t = texto.replace(" ", "").lower()
        return t == t[::-1]
  limite_segundos: 2
  explicacion: ...
  referencia: https://docs.python.org/3/library/stdtypes.html#str.lower
```

## Risks / Trade-offs

- [Opción A: resultado manipulable] → Se acepta en uso personal; las estadísticas lo indican como «autocorregido».
- [Opción B: escape del contenedor] → gVisor o nsjail, usuario sin privilegios, sin red, *seccomp* y límites de cgroups; nunca se monta el *socket* de Docker en la consola.
- [Salidas enormes o bucles infinitos] → Límite de tiempo, de memoria y de tamaño de salida en cualquier opción.

## Open Questions

- ¿Opción A, B o C?
- ¿Qué lenguajes hacen falta al principio?
- ¿La nota de estos ejercicios cuenta igual en las estadísticas que la de los demás?
