# Servicios del módulo 02

| Servicio | Caso de uso | Cuándo NO usarlo |
|---|---|---|
| Microsoft Foundry | Modelos, agentes y herramientas en un proyecto | Entrenar ML clásico a medida: Azure Machine Learning |
| Foundry Agent Service | Agentes con herramientas y varios pasos | Una sola respuesta sin herramientas: la API Responses |
| Azure Language | Datos personales (PII), idioma, entidades y textos de salud | Sentimiento, frases clave o resumen en un proyecto nuevo (funciones heredadas): un modelo generativo |
| Azure Speech | Transcribir, sintetizar y traducir voz | Conversación hablada completa con un agente: Voice Live o un modelo de audio en tiempo real |
| Voice Live | Agentes de voz con supresión de ruido, interrupciones y avatar | Solo transcribir o leer un texto: Azure Speech |
| Azure Content Understanding | Datos estructurados de documentos, imágenes, audio y vídeo | Preguntas abiertas sobre una foto: un modelo multimodal; ejecutar en local sin conexión: contenedores de Document Intelligence |
| Azure Document Intelligence | Formularios estándar, modelos entrenados con ejemplos etiquetados y contenedores locales | Documentos variados o no estructurados, audio o vídeo: Content Understanding |
| Azure Vision | Funciones heredadas de imagen y OCR en soluciones existentes | Análisis de imagen nuevo (Image Analysis 4.0 está obsoleto): un modelo multimodal o Content Understanding |
| Azure Face | Detectar y comparar caras, con acceso limitado | Deducir emociones o género: Microsoft retiró esas funciones y no indica sustituto |
