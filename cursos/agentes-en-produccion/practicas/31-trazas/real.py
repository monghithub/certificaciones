"""La misma traza con un modelo real servido por Ollama. Los tiempos y las respuestas varían en cada máquina."""
import time

from laboratorio.agente import Agente
from laboratorio.modelo import ModeloOllama
from laboratorio.tienda import Tienda
from main import Trazador, pintar

VER = ("gen_ai.usage.input_tokens", "gen_ai.usage.output_tokens", "error.type", "gen_ai.tool.call.arguments")

t = Trazador(lambda: time.perf_counter_ns() // 1_000_000, "conv-real", contenido=True)
r = Agente(ModeloOllama(), Tienda().herramientas(), al_ocurrir=t.al_ocurrir).ejecutar(
    "Quiero devolver la lámpara del pedido A-1001: llegó rota. Mi correo es ana@example.com")
pintar(t.raiz, VER, t.raiz.inicio)
print(f"{r.motivo}: {r.texto}")
