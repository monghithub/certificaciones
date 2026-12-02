# Temario propuesto

Borrador para la revisión. En la etapa de cada nivel pasa a `cursos/orientacion-a-objetos/fuentes/dominio-N.md`.

## Nivel 1: Iniciación

- **1.1 Por qué objetos.** 1.1.1 El problema de la programación estructurada al crecer · 1.1.2 Objeto: estado, comportamiento e identidad · 1.1.3 Objetos que colaboran enviándose mensajes
- **1.2 Clases y objetos.** 1.2.1 La clase como molde y la instancia · 1.2.2 Atributos y métodos · 1.2.3 Constructores e inicialización · 1.2.4 Referencias, `null` y `None`
- **1.3 Primer programa.** 1.3.1 Modelar un caso sencillo de principio a fin · 1.3.2 Sintaxis de Java y Python lado a lado · 1.3.3 Ejecutar, imprimir y depurar objetos

## Nivel 2: Básico

- **2.1 Encapsulación.** 2.1.1 Visibilidad en Java y convenciones en Python · 2.1.2 Invariantes · 2.1.3 Propiedades y accesores con criterio
- **2.2 Herencia.** 2.2.1 Subclases y `super` · 2.2.2 Sobrescritura y `@Override` · 2.2.3 Jerarquías y la clase raíz (`Object`, `object`)
- **2.3 Polimorfismo.** 2.3.1 Despacho dinámico · 2.3.2 Sobrecarga en Java y su ausencia en Python · 2.3.3 *Duck typing*
- **2.4 Abstracción.** 2.4.1 Clases abstractas (`abstract`, `abc`) · 2.4.2 Interfaces y protocolos (`interface`, `Protocol`) · 2.4.3 Programar contra la abstracción
- **2.5 Relaciones entre clases.** 2.5.1 Asociación, agregación y composición · 2.5.2 Diagramas de clases UML
- **2.6 Identidad e igualdad.** 2.6.1 `equals`/`hashCode` y `__eq__`/`__hash__` · 2.6.2 Representación textual · 2.6.3 Miembros de clase y estáticos

## Nivel 3: Medio

- **3.1 Composición frente a herencia.** 3.1.1 Herencia frágil · 3.1.2 Delegación · 3.1.3 Criterio de decisión
- **3.2 Principios de diseño.** 3.2.1 Cohesión y acoplamiento · 3.2.2 Ley de Deméter y «Tell, don't ask» · 3.2.3 SOLID aplicado (enlace al tema existente)
- **3.3 Inmutabilidad y objetos de valor.** 3.3.1 `record` y `dataclass(frozen=True)` · 3.3.2 Copias defensivas · 3.3.3 Objetos de valor frente a entidades
- **3.4 Errores.** 3.4.1 Excepciones en el diseño de clases · 3.4.2 Comprobadas y no comprobadas · 3.4.3 Recursos (`try-with-resources`, `with`)
- **3.5 Genéricos y tipos.** 3.5.1 Genéricos en Java · 3.5.2 Tipado en Python (`TypeVar`, genéricos) · 3.5.3 Límites y borrado de tipos
- **3.6 Patrones más usados.** 3.6.1 Estrategia y plantilla · 3.6.2 Fábrica y constructor · 3.6.3 Observador, decorador y adaptador (enlace al tema existente)
- **3.7 Probar código OO.** 3.7.1 Pruebas unitarias (JUnit, `pytest`) · 3.7.2 Dobles de prueba · 3.7.3 Diseñar para poder probar

## Nivel 4: Experto

- **4.1 Subtipado.** 4.1.1 Sustitución de Liskov y contratos · 4.1.2 Varianza (comodines, `TypeVar` covariante y contravariante) · 4.1.3 Subtipado nominal y estructural
- **4.2 Despacho.** 4.2.1 Despacho simple y múltiple · 4.2.2 *Double dispatch* y visitante · 4.2.3 Jerarquías cerradas y coincidencia de patrones (`sealed`, `match`)
- **4.3 Reutilización avanzada.** 4.3.1 Herencia múltiple y MRO de Python · 4.3.2 Métodos por defecto en interfaces · 4.3.3 *Mixins*
- **4.4 Metaprogramación.** 4.4.1 Reflexión en Java · 4.4.2 Descriptores y metaclases · 4.4.3 Decoradores de clase y anotaciones
- **4.5 Modelado de dominio.** 4.5.1 Entidades, valores y agregados · 4.5.2 Modelo anémico frente a modelo rico (enlace a DDD)
- **4.6 Objetos y funciones.** 4.6.1 Lambdas y funciones como objetos · 4.6.2 Cuándo elegir cada estilo
- **4.7 Ciclo de vida.** 4.7.1 Recolección de basura · 4.7.2 Referencias débiles y limpieza (`Cleaner`, `weakref`)
- **4.8 Diseño de API y antipatrones.** 4.8.1 Objeto dios, herencia por conveniencia y *getters* de todo · 4.8.2 Diseñar clases para otros
