# Laboratorio: chat, agente y voz con Foundry desde un contenedor

**Objetivo:** ejecutar los ejemplos del módulo (tareas 2.1 y 2.2) desde un contenedor.

> Los comandos parten de la documentación oficial (consultada el 2026-11-28) y no se han ejecutado al escribir el laboratorio: comprobarlos forma parte de la práctica.

## Requisitos y coste

- **Cuenta.** Una suscripción de Azure. La [cuenta gratuita](https://azure.microsoft.com/en-us/free/) da un crédito de 200 USD para usar en 30 días; para seguir después hay que pasar a pago por uso, y algunos servicios tienen cantidades gratuitas mensuales (por ejemplo, 0,5 millones de caracteres neuronales al mes de síntesis de voz). La página no indica cantidades gratuitas para Foundry Models ni para Foundry Agent Service: los *tokens* del modelo **se pagan** (consultado el 4 de diciembre de 2026).
- **Permisos.** Para crear el recurso y el proyecto en el **portal** necesitas permisos de creación en la suscripción o el grupo de recursos. El **código** se autentica con tu identidad (`az login`) y necesita el rol **Foundry User** en el proyecto: tener acceso al portal no basta si ese rol falta.
- **Coste.** Se paga por *token* y por uso de los servicios. Consulta los precios vigentes de tu región y **crea un presupuesto con alerta** en [Cost Management](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) antes de empezar. Ojo: el presupuesto **avisa, pero no detiene** el consumo.

## Pasos

1. En `ai.azure.com`, crea un proyecto y despliega un modelo de chat con el tipo **Global Standard** (pago por uso).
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
7. **Investiga:** graba un audio de un minuto sin pausas y transcríbelo con `recognize_once_async`. ¿Dónde se corta? Compáralo con lo que dicen el inicio rápido (30 segundos) y la guía de reconocimiento (15 segundos), y prueba después el reconocimiento continuo.

## Limpieza obligatoria

Borra el grupo de recursos del laboratorio al terminar:

```bash
az group delete --name <grupo-del-laboratorio>
```

Los despliegues de capacidad reservada cobran por hora aunque no se usen: no los crees para este laboratorio.

## Preguntas de reflexión

- ¿Por qué el código no lleva claves? *Porque `DefaultAzureCredential` usa tu sesión de Microsoft Entra; así no hay secretos que se filtren en el repositorio.*
- ¿Qué pasa si llamas con el nombre del modelo en lugar del nombre del despliegue? *La llamada falla si no coinciden: el código siempre usa el nombre del despliegue.*
- ¿Qué guarda la conversación? *Los items de los turnos anteriores (mensajes, llamadas a herramientas y resultados), para mantener el contexto.*
- ¿Qué cambia al modificar las instrucciones del agente? *El comportamiento de todas las respuestas: las instrucciones son el equivalente al mensaje de sistema.*
- ¿Qué harías con un audio de una hora? *Reconocimiento continuo; con miles de grabaciones, transcripción por lotes.*
