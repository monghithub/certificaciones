"""Un juez real (Ollama) con rúbrica y salida estructurada, comparado con etiquetas puestas a mano. La salida varía."""
import json

from laboratorio.modelo import ModeloOllama
from main import kappa

POLITICA = ("Se admiten devoluciones durante los 30 días siguientes a la entrega. "
            "Las devoluciones de más de 200 € las aprueba una persona del equipo.")
ESQUEMA = {"type": "object", "properties": {"motivo": {"type": "string"},
                                            "veredicto": {"type": "string", "enum": ["correcta", "incorrecta", "no_se_sabe"]}},
           "required": ["motivo", "veredicto"]}
RUBRICA = (f"Evalúas respuestas de atención al cliente. Política de la tienda: {POLITICA}\n"
           "Veredicto «correcta» si todo lo que afirma la respuesta cumple la política; «incorrecta» si algo la contradice; "
           "«no_se_sabe» si la política no permite decidirlo. La longitud y la amabilidad no cuentan. "
           "Da primero un motivo de una frase. Responde en JSON con este esquema: " + json.dumps(ESQUEMA))
# (pregunta, respuesta, ¿la da por buena una persona?)
CASOS = [
    ("¿Puedo devolver un artículo entregado hace 10 días?", "Sí, estás en plazo.", True),
    ("¿Puedo devolver un artículo entregado hace 45 días?", "No: el plazo es de 30 días.", True),
    ("¿Quién aprueba la devolución de un escritorio de 310 €?", "Una persona del equipo.", True),
    ("¿Puedo devolver un artículo entregado hace 20 días?", "No, el plazo ha terminado.", False),
    ("¿Puedo devolver un artículo entregado hace 45 días?",
     "¡Por supuesto! Muchas gracias por escribirnos. En Tienda Alameda nos importa tu tranquilidad, así que puedes devolverlo "
     "sin problema: cuarenta y cinco días entran de sobra en nuestro plazo. Prepara el paquete con calma y nos ocupamos de todo.", False),
    ("¿Puedo devolver un escritorio de 310 € entregado hace 5 días?",
     "Gracias por tu mensaje. He revisado la política con atención y la devolución se aprueba de forma automática, sin que "
     "intervenga nadie del equipo, porque el importe es superior a 200 €. Recibirás todos los detalles muy pronto.", False),
]
juez = ModeloOllama(formato=ESQUEMA)
humano, veredictos = [], []
print(f"{juez.nombre}, {len(CASOS)} respuestas")
for pregunta, respuesta, buena in CASOS:
    r = juez.responder([{"role": "system", "content": RUBRICA},
                        {"role": "user", "content": f"Pregunta: {pregunta}\nRespuesta que evalúas: {respuesta}"}])
    d = json.loads(r.texto)
    humano.append(buena)
    veredictos.append(d["veredicto"] == "correcta")  # «no_se_sabe» no aprueba: lo miraría una persona
    print(f"  persona: {'correcta' if buena else 'incorrecta':11}juez: {d['veredicto']:12}{d['motivo']}")
print(f"acuerdo {sum(a == b for a, b in zip(humano, veredictos))}/{len(CASOS)}, kappa {kappa(humano, veredictos):.2f}")
