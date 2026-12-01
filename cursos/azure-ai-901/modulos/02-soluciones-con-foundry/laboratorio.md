# Laboratorio: chat, agente y voz con Foundry desde un contenedor

**Objetivo:** ejecutar los ejemplos del módulo (tareas 2.1 y 2.2) desde un contenedor.

> Los comandos parten de la documentación oficial (consultada el 2026-11-28) y no se han ejecutado al escribir el laboratorio: comprobarlos forma parte de la práctica.

## Requisitos y coste

- Una suscripción de Azure y permiso para crear un recurso de Foundry. Los permisos del portal y los de la identidad que usa el código son distintos: asegúrate de que tu usuario tiene un rol de uso en el proyecto.
- **Tiene coste**: se paga por *token* y por uso de los servicios. Consulta los precios vigentes de tu región y **crea una alerta de presupuesto** en Azure Cost Management antes de empezar.

## Pasos

1. En `ai.azure.com`, crea un proyecto y despliega un modelo de chat.
2. Crea un `Dockerfile`:

   ```dockerfile
   FROM python:3.13-slim
   RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates gnupg \
       && curl -sL https://aka.ms/InstallAzureCLIDeb | bash && rm -rf /var/lib/apt/lists/*
   RUN pip install --no-cache-dir "azure-ai-projects>=2.3.0" "openai>=3.0.0" azure-identity azure-cognitiveservices-speech
   WORKDIR /lab
   ```

3. Construye, entra e inicia sesión:

   ```bash
   docker build -t lab-ai901 .
   docker run --rm -it -v "$PWD":/lab lab-ai901 bash
   az login --use-device-code
   ```

4. Guarda el cliente de chat del módulo como `chat.py`, pon tu punto de conexión y tu despliegue, y ejecútalo.
5. Repite con el agente. Cambia sus instrucciones y observa la diferencia.
6. Crea un recurso de Speech, exporta `SPEECH_KEY` y `ENDPOINT`, y transcribe un fichero WAV corto.

## Limpieza obligatoria

Borra el grupo de recursos del laboratorio al terminar:

```bash
az group delete --name <grupo-del-laboratorio>
```

Los despliegues de capacidad reservada cobran por hora aunque no se usen: no los crees para este laboratorio.

## Preguntas de reflexión

- ¿Por qué el código no lleva claves? *Porque `DefaultAzureCredential` usa tu sesión de Microsoft Entra.*
- ¿Qué guarda la conversación? *Los turnos anteriores, para mantener el contexto.*
- ¿Qué harías con un audio de una hora? *Reconocimiento continuo o por lotes.*
