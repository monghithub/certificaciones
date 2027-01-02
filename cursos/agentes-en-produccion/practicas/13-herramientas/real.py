"""Las dos versiones de la herramienta con un modelo real servido por Ollama. La salida varía entre máquinas y versiones."""
from laboratorio.agente import Agente
from laboratorio.modelo import ModeloOllama
from main import BUENA, MALA

modelo = ModeloOllama()
for h in (MALA, BUENA):
    r = Agente(modelo, [h]).ejecutar("¿Ha llegado mi pedido 1001?")
    print(f"{modelo.nombre} · {h.nombre}")
    for m in r.mensajes[2:]:
        print(f"  {m['role']}: {m['content'] or m.get('tool_calls')}")
    print(f"  parada: {r.motivo}; tokens de entrada {r.uso.entrada}, de salida {r.uso.salida}")
