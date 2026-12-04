# Antipatrones

## Objetivos de aprendizaje

- **4.8.1** Reconocer antipatrones de diseño orientado a objetos.

## Soluciones que parecen buenas

Un **antipatrón** es una solución frecuente que parece razonable pero cuesta más de lo que resuelve. Casi todos los de la orientación a objetos son el incumplimiento de algo que ya has visto en el curso:

| Antipatrón | Síntoma | Lo que incumple | Remedio |
|---|---|---|---|
| **Objeto dios** | Una clase enorme (`Gestor`, `Utilidades`, `Sistema`) de la que dependen casi todas | Cohesión, responsabilidad única | Repartir por responsabilidades |
| **Modelo anémico** | Clases con solo getters y setters; reglas en servicios | Encapsulación, «pide, no preguntes» | Mover las reglas a la entidad o al agregado |
| **Getters y setters de todo** | Cada atributo, expuesto | Encapsulación | Métodos de negocio; setters solo si validan |
| **Herencia por conveniencia** | Heredar para reutilizar código sin «es un» | Liskov, criterio de herencia | Composición |
| **Obsesión por los primitivos** | `int` para dinero, `String` para correos y fechas | Objetos de valor | Tipos propios: `Dinero`, `Email` |
| **Cadenas de llamadas** | `a.getB().getC().getD()` | Ley de Deméter | Pedir al objeto que tiene los datos |
| **Estado global mutable** | Atributos estáticos que cambian, *singletons* con estado | Acoplamiento, facilidad de prueba | Pasar las dependencias, objetos con estado propio |
| **Abstracción especulativa** | Interfaces con una implementación, capas «por si acaso» | Diseño con criterio | Crear la abstracción cuando aparezca la necesidad |

## El caso de la práctica

```java pestaña
// Anémica: la lista sale entera y nada impide estados inválidos
AgendaAnemica mala = new AgendaAnemica();
mala.getHorasOcupadas().add(10);
mala.getHorasOcupadas().add(10);   // dos citas a la misma hora
mala.getHorasOcupadas().add(23);   // fuera de horario
// Anémica: [10, 10, 23]
```

```python pestaña
# Anémica: datos públicos; cada quien que la usa debe acordarse de validar
mala = AgendaAnemica()
mala.horas_ocupadas.append(10)
mala.horas_ocupadas.append(10)     # dos citas a la misma hora
mala.horas_ocupadas.append(23)     # fuera de horario
# Anémica: [10, 10, 23]
```

## Cómo detectarlos

- **Por el nombre:** `Gestor`, `Manager`, `Helper`, `Utils`, `Datos`.
- **Por los cambios:** si cada petición de negocio toca la misma clase, o una misma regla se cambia en varios sitios.
- **Por las pruebas:** si cuesta probar una clase, suele tener demasiadas responsabilidades o dependencias ocultas.
- **Con herramientas:** analizadores estáticos detectan clases y métodos demasiado grandes. El tema [Olores de código](/c/informatica-basica/modulo/34-codigo-limpio-y-refactorizacion/02-olores-de-codigo) de «Informática Básica» los cataloga.

## Puntos clave

- Un antipatrón parece razonable pero cuesta más de lo que resuelve.
- Objeto dios, modelo anémico, getters de todo y herencia por conveniencia son los más frecuentes en orientación a objetos.
- La obsesión por los primitivos se corrige con objetos de valor; las cadenas de llamadas, con «pide, no preguntes».
- El estado global mutable y las abstracciones especulativas también son antipatrones.
- Se detectan por los nombres, por cómo se reparten los cambios y por la dificultad de probar.

## Referencias

- En «Informática Básica»: [Olores de código](/c/informatica-basica/modulo/34-codigo-limpio-y-refactorizacion/02-olores-de-codigo) y [Refactorizar con seguridad](/c/informatica-basica/modulo/34-codigo-limpio-y-refactorizacion/03-refactorizar-con-seguridad).
- dev.java, [Object-Oriented Programming Concepts](https://dev.java/learn/language/oop/classes/).
