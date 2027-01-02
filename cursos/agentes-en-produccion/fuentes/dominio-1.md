# Bloque 1: Diseño

- **Tipo de fuente:** temario propio de este curso. **No es una guía oficial de examen.**
- **Fecha:** 2027-01-02
- **Lector:** sabe programar en Python y ha llamado alguna vez a un modelo de lenguaje.
- **Peso en el curso:** 20 %

## Task Statement 1.1

Decidir si un problema necesita un agente

### Objectives

1. **1.1.1** Distinguir una llamada única, un flujo de trabajo y un agente por quién decide los pasos
2. **1.1.2** Valorar si un agente compensa por su coste, su latencia y su riesgo
3. **1.1.3** Definir el alcance y los criterios de éxito de un agente antes de construirlo

## Task Statement 1.2

Construir el bucle de un agente

### Objectives

1. **1.2.1** Implementar el bucle de mensajes, llamadas a herramientas y resultados
2. **1.2.2** Limitar el bucle con condiciones de parada y presupuestos
3. **1.2.3** Obtener y validar salidas estructuradas

## Task Statement 1.3

Diseñar herramientas para un agente

### Objectives

1. **1.3.1** Definir el contrato de una herramienta: nombre, descripción y esquema de parámetros
2. **1.3.2** Devolver resultados y errores que ayuden al agente a corregirse
3. **1.3.3** Hacer seguras las herramientas que escriben con validación e idempotencia

## Task Statement 1.4

Gestionar el contexto y la memoria

### Objectives

1. **1.4.1** Repartir el presupuesto de contexto entre instrucciones, historial, herramientas y datos
2. **1.4.2** Reducir el historial con recorte, resumen y notas externas
3. **1.4.3** Diseñar la memoria entre sesiones: qué guardar, cuándo olvidar y cómo protegerla

## Task Statement 1.5

Elegir la orquestación

### Objectives

1. **1.5.1** Aplicar los patrones de flujo: encadenar, enrutar, paralelizar y evaluar y corregir
2. **1.5.2** Coordinar varios agentes con un orquestador y trabajadores
3. **1.5.3** Decidir cuándo un sistema de varios agentes no compensa
