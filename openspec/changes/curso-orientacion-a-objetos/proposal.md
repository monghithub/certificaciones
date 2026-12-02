## Why

El responsable pide un curso de orientación a objetos «con varios niveles: iniciación a la orientación a objetos, básico (conocimientos básicos profundizando en ellos), medio y experto». En el catálogo no hay ninguno: «Informática Básica» tiene SOLID, patrones de diseño, código limpio y DDD, que dan la base por sabida, y nada de iniciación ni de nivel básico. Decidió los ejemplos en **Java y Python** y un **curso nuevo con los cuatro niveles**.

## What Changes

- **Curso nuevo `orientacion-a-objetos`** («Programación orientada a objetos») en la consola, con su progreso, tests de repaso y glosario.
- **Cuatro niveles, uno por dominio:** Iniciación, Básico, Medio y Experto. Cada nivel tiene sus módulos y sus objetivos.
- **Temario propio:** no hay guía oficial de examen, así que `fuentes/dominio-N.md` recoge un temario redactado para este curso (lo dice expresamente). Las referencias de las preguntas y del glosario son la documentación oficial de los lenguajes.
- **Java y Python en todo:** cada concepto con su ejemplo en los dos lenguajes, en pestañas, y una tabla de diferencias donde las haya (visibilidad, interfaces frente a protocolos, sobrecarga, herencia múltiple).
- **Prácticas ejecutadas** en contenedores (JDK y Python oficiales, versiones fijas), con el código en el curso y su salida real. Nada se da por ejecutado sin ejecutarlo.
- **Enlaces, no copias:** los niveles Medio y Experto enlazan con SOLID, patrones, código limpio y DDD de «Informática Básica», y profundizan solo en lo propio de la orientación a objetos.
- **Por etapas, una por nivel**, cada una con su PR y su revisión: 1) curso, temario e Iniciación; 2) Básico; 3) Medio; 4) Experto.
- **Sin simulacro:** no hay examen que imitar. Los tests salen del banco de repaso y de preguntas de escenario de cada módulo.

## Capabilities

### New Capabilities
- `curso-orientacion-a-objetos`: el curso, su temario por niveles y sus reglas propias.

## Impact

- `cursos/orientacion-a-objetos/` (manifiesto, temario, reglas propias, módulos, bancos, glosario) y la tabla de cursos del `README.md`.
- `fuentes_oficiales`: `docs.oracle.com`, `dev.java`, `openjdk.org`, `docs.python.org` y `peps.python.org`.
- Sin cambios en la consola. Si el validador o la cobertura asumen una guía oficial, se ajustan con su prueba.
- Despliegue: el curso entra en la imagen publicada y llega a atlas con cada etapa.
