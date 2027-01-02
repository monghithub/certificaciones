"""Caché de prefijo en un modelo real servido por Ollama: el mismo prefijo, o un prefijo que cambia en cada petición."""
import json
import os
import urllib.request
from typing import Any

from laboratorio.tienda import POLITICAS

URL, MODELO = os.environ["OLLAMA_URL"] + "/api/chat", os.environ["MODELO"]
NORMAS = "\n".join(f"Norma {i}. {t}" for i, t in enumerate(list(POLITICAS.values()) * 8, 1))
PREGUNTAS = ("¿Cuánto cuesta el envío?", "¿Qué garantía tengo?", "¿Cuántos días tengo para devolver?")


def medir(sistema: str, pregunta: str) -> dict[str, Any]:
    cuerpo = {"model": MODELO, "stream": False, "think": False, "options": {"temperature": 0, "seed": 7, "num_predict": 20},
              "messages": [{"role": "system", "content": sistema}, {"role": "user", "content": pregunta}]}
    peticion = urllib.request.Request(URL, json.dumps(cuerpo).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(peticion, timeout=300) as r:
        return json.load(r)


medir("Hola", "Hola")  # carga el modelo, para que no cuente en la primera medida
for titulo, plantilla in (("prefijo estable", "{n}\nAhora son las 10:0{i}."), ("hora al principio", "Ahora son las 11:0{i}.\n{n}")):
    print(titulo)
    for i, pregunta in enumerate(PREGUNTAS):
        d = medir(plantilla.format(n=NORMAS, i=i), pregunta)
        print(f"  petición {i + 1}: {d['prompt_eval_count']} tokens de entrada, {d.get('prompt_eval_cached_count', 0)} de la caché, "
              f"{d['prompt_eval_duration'] / 1e6:.0f} ms en procesar la entrada")
