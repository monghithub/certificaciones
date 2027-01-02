# Bloque 2: Evaluación

- **Tipo de fuente:** temario propio de este curso. **No es una guía oficial de examen.**
- **Fecha:** 2027-01-02
- **Lector:** ha hecho el bloque de Diseño y sabe escribir pruebas unitarias.
- **Peso en el curso:** 25 %

## Task Statement 2.1

Entender qué se evalúa en un agente

### Objectives

1. **2.1.1** Explicar por qué las pruebas clásicas no bastan para un sistema no determinista
2. **2.1.2** Distinguir la evaluación del resultado, de la trayectoria y de cada paso
3. **2.1.3** Elegir métricas de calidad, de seguridad, de coste y de latencia

## Task Statement 2.2

Construir conjuntos de casos

### Objectives

1. **2.2.1** Crear casos a partir de fallos reales, de requisitos y de situaciones límite
2. **2.2.2** Repartir los casos por categorías y separar los de desarrollo de los reservados
3. **2.2.3** Versionar los casos y evitar que se filtren o queden obsoletos

## Task Statement 2.3

Elegir y calibrar evaluadores

### Objectives

1. **2.3.1** Escribir evaluadores deterministas sobre el estado final y la trayectoria
2. **2.3.2** Usar un modelo como juez con una rúbrica y conocer sus sesgos
3. **2.3.3** Calibrar un juez comparándolo con etiquetas humanas

## Task Statement 2.4

Comparar versiones con rigor

### Objectives

1. **2.4.1** Medir la variabilidad repitiendo los casos y distinguir pass@k de pass^k
2. **2.4.2** Calcular un intervalo de confianza para una tasa de acierto
3. **2.4.3** Comparar dos versiones con los mismos casos y decidir si la diferencia es real

## Task Statement 2.5

Integrar la evaluación en la integración continua

### Objectives

1. **2.5.1** Organizar las evaluaciones por niveles según su coste y su frecuencia
2. **2.5.2** Definir umbrales y regresiones que bloquean un cambio
3. **2.5.3** Automatizar la puerta en un flujo de integración continua y conservar los resultados
