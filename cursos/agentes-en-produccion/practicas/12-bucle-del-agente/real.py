"""El mismo bucle con un modelo real servido por Ollama. La salida varía entre máquinas y versiones."""
from laboratorio.modelo import ModeloOllama
from laboratorio.tienda import Tienda
from main import ESQUEMA, bucle, extraer_ficha

modelo = ModeloOllama()
for peticion in ("¿En qué estado está mi pedido A-1001?", "Quiero devolver la cafetera, pedido A-1003. No me gusta."):
    print(f"{modelo.nombre} · {peticion}")
    print(" ", bucle(modelo, Tienda().herramientas(), peticion))

con_esquema = ModeloOllama(formato=ESQUEMA)  # Ollama limita la generación a este esquema
for peticion in ("Quiero devolver la cafetera, pedido A-1003. No me gusta.", "Quiero devolver la cafetera"):
    print(f"{modelo.nombre} · ficha de «{peticion}»")
    print(" ", extraer_ficha(con_esquema, peticion))
