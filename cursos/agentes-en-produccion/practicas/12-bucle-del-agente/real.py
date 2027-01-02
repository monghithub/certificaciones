"""El mismo bucle con un modelo real servido por Ollama. La salida varía entre máquinas y versiones."""
from laboratorio.modelo import ModeloOllama
from laboratorio.tienda import Tienda
from main import bucle

modelo = ModeloOllama()
for peticion in ("¿En qué estado está mi pedido A-1001?", "Quiero devolver la cafetera, pedido A-1003. No me gusta."):
    print(f"{modelo.nombre} · {peticion}")
    print(" ", bucle(modelo, Tienda().herramientas(), peticion))
