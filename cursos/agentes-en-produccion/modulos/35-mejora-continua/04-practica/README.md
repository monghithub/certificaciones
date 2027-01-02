# Práctica: del tráfico al caso de evaluación

## Objetivos de aprendizaje

- **3.5.1** Evaluar una muestra diaria y avisar de una desviación.
- **3.5.2** Medir el alcance de un fallo con una muestra al azar y otra dirigida.
- **3.5.3** Agrupar los fallos y convertir el mayor en un caso de evaluación.

## Qué vas a hacer

Simular diez días de tráfico, con 500 conversaciones diarias. El séptimo, el formulario de la web empieza a escribir parte de los códigos de pedido sin guion. Nadie ha tocado el agente. El programa evalúa una muestra, nota el cambio, agrupa los fallos, crea el caso y comprueba la corrección.

El tráfico, las quejas y el modelo son simulados. El evaluador es código: compara la respuesta con el dato verdadero de la tienda. En un agente real, parte de esa comprobación la haría un modelo juez calibrado.

## El código

[//]: # (practica:35-mejora-continua)

```python
"""Muestra de producción, desviación, grupos de fallos y caso de evaluación nuevo. El tráfico y el modelo son simulados."""
import json
import random
import re
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, replace

from laboratorio.agente import Agente, Resultado
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta
from laboratorio.tienda import PEDIDOS, POLITICAS, Tienda

CODIGO = re.compile(r"A-?\d{4}")


@dataclass(frozen=True, eq=False)  # dos conversaciones con el mismo texto son distintas
class Conversacion:
    dia: int
    peticion: str
    resultado: Resultado
    queja: bool


def regla(azar: random.Random):
    def decidir(mensajes: Sequence[Mensaje]) -> Respuesta:
        ultimo = mensajes[-1]
        if ultimo["role"] == "user":
            if azar.random() < 0.03:  # de vez en cuando responde sin mirar: el fallo de fondo
                return Respuesta("Todo va bien con tu pedido.")
            codigo = CODIGO.search(ultimo["content"])
            return Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": codigo[0]}) if codigo
                                       else Llamada("buscar_politica", {"tema": "envios"}),))
        d = json.loads(ultimo["content"])
        if "error" in d:
            return Respuesta("No encuentro ese pedido.")
        return Respuesta(d["resultado"] if isinstance(d["resultado"], str) else f"Tu pedido está {d['resultado']['estado']}.")
    return decidir


def atender(peticion: str, azar: random.Random, corregido: bool = False) -> Resultado:
    tienda = Tienda()
    hs = tienda.herramientas()
    if corregido:  # la herramienta acepta el código con o sin guion
        hs[0] = replace(hs[0], funcion=lambda codigo: tienda.consultar_pedido(re.sub(r"^A-?", "A-", codigo)))
    return Agente(ModeloReglas(regla(azar)), hs).ejecutar(peticion)


def acierta(peticion: str, r: Resultado) -> bool:
    """Evaluador determinista: la respuesta contiene el dato verdadero, sacado de la tienda y no del agente."""
    codigo = CODIGO.search(peticion)
    return (PEDIDOS[re.sub(r"^A-?", "A-", codigo[0])]["estado"] if codigo else POLITICAS["envios"]) in r.texto


def forma(peticion: str) -> str:
    c = CODIGO.search(peticion)
    return "sin código" if not c else "con guion en el código" if "-" in c[0] else "con código sin guion"


def distancia(a: Sequence[str], b: Sequence[str]) -> float:
    """Distancia de variación total entre dos repartos: 0 si son iguales, 1 si no comparten nada."""
    ca, cb = Counter(a), Counter(b)
    return sum(abs(ca[k] / len(a) - cb[k] / len(b)) for k in ca | cb) / 2


def trafico(azar: random.Random) -> list[Conversacion]:
    """Diez días. Desde el séptimo, el formulario de la web escribe los códigos sin guion en parte de los mensajes."""
    salida = []
    for dia in range(1, 11):
        for _ in range(500):
            codigo = azar.choice(list(PEDIDOS))
            if dia >= 7 and azar.random() < 0.3:
                codigo = codigo.replace("-", "")
            p = "¿Cuánto cuesta el envío?" if azar.random() < 0.4 else f"¿Cómo va mi pedido {codigo}? Soy ana@example.com"
            r = atender(p, azar)
            salida.append(Conversacion(dia, p, r, queja=azar.random() < (0.02 if acierta(p, r) else 0.25)))
    return salida


def main() -> None:
    azar = random.Random(35)
    todas = trafico(azar)
    muestra = [c for c in todas if azar.random() < 0.2]  # al azar: sirve para estimar la tasa de fallo
    referencia = [forma(c.peticion) for c in muestra if c.dia <= 5]
    sorteos = sorted(distancia(azar.choices(referencia, k=100), referencia) for _ in range(1000))
    limite = sorteos[989]  # lo que se separa por puro azar una muestra de 100, salvo 1 vez de cada 100
    print(f"1. Muestra diaria del 20 %; referencia, días 1 a 5; límite de desviación {limite:.3f}")
    for dia in range(5, 11):
        hoy = [c for c in muestra if c.dia == dia]
        d = distancia([forma(c.peticion) for c in hoy], referencia)
        fallos = sum(not acierta(c.peticion, c.resultado) for c in hoy)
        print(f"   día {dia}: n={len(hoy)}, fallos {fallos / len(hoy):.1%}, desviación {d:.3f}{'  <- AVISO' if d > limite else ''}")

    print("2. La muestra dirigida (quejas) encuentra fallos, pero no mide la tasa. Días 7 a 10:")
    recientes = [c for c in todas if c.dia >= 7]
    for nombre, cs in (("todo el tráfico", recientes), ("muestra al azar", [c for c in muestra if c.dia >= 7]),
                       ("solo con queja", [c for c in recientes if c.queja])):
        print(f"   {nombre}: n={len(cs)}, fallos {sum(not acierta(c.peticion, c.resultado) for c in cs) / len(cs):.1%}")

    print("3. Fallos agrupados por síntoma (muestra al azar y quejas)")
    fallidas = [c for c in recientes if (c.queja or c in muestra) and not acierta(c.peticion, c.resultado)]
    grupos = Counter((forma(c.peticion), len(c.resultado.trayectoria), c.resultado.texto) for c in fallidas)
    for (f, llamadas, texto), n in grupos.most_common(3):
        print(f"   {n} × mensaje {f}, {llamadas} llamadas, «{texto}»")

    print("4. El grupo mayor se convierte en un caso")
    (f, _, texto), _ = grupos.most_common(1)[0]
    origen = next(c for c in fallidas if forma(c.peticion) == f and c.resultado.texto == texto)
    caso = {"id": "prod-001", "categoria": "código sin guion", "origen": f"producción, día {origen.dia}",
            "peticion": re.sub(r"\S+@\S+", "cliente@example.com", CODIGO.sub("A1001", origen.peticion)),  # sin datos del cliente
            "espera": "entregado"}
    print("  ", json.dumps(caso, ensure_ascii=False))
    for nombre, corregido in (("versión actual", False), ("versión corregida", True)):
        for peticion in (caso["peticion"], "¿Cómo va mi pedido A-1001?"):
            bien = sum(caso["espera"] in atender(peticion, azar, corregido).texto for _ in range(50))
            print(f"   {nombre}, «{peticion[:26]}»: {bien} de 50")


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Muestra diaria del 20 %; referencia, días 1 a 5; límite de desviación 0.114
   día 5: n=82, fallos 2.4%, desviación 0.013
   día 6: n=105, fallos 2.9%, desviación 0.026
   día 7: n=89, fallos 22.5%, desviación 0.202  <- AVISO
   día 8: n=93, fallos 16.1%, desviación 0.209  <- AVISO
   día 9: n=99, fallos 13.1%, desviación 0.150  <- AVISO
   día 10: n=99, fallos 21.2%, desviación 0.172  <- AVISO
2. La muestra dirigida (quejas) encuentra fallos, pero no mide la tasa. Días 7 a 10:
   todo el tráfico: n=2000, fallos 19.5%
   muestra al azar: n=380, fallos 18.2%
   solo con queja: n=134, fallos 73.9%
3. Fallos agrupados por síntoma (muestra al azar y quejas)
   122 × mensaje con código sin guion, 1 llamadas, «No encuentro ese pedido.»
   13 × mensaje con guion en el código, 0 llamadas, «Todo va bien con tu pedido.»
   11 × mensaje sin código, 0 llamadas, «Todo va bien con tu pedido.»
4. El grupo mayor se convierte en un caso
   {"id": "prod-001", "categoria": "código sin guion", "origen": "producción, día 7", "peticion": "¿Cómo va mi pedido A1001? Soy cliente@example.com", "espera": "entregado"}
   versión actual, «¿Cómo va mi pedido A1001? »: 0 de 50
   versión actual, «¿Cómo va mi pedido A-1001?»: 48 de 50
   versión corregida, «¿Cómo va mi pedido A1001? »: 50 de 50
   versión corregida, «¿Cómo va mi pedido A-1001?»: 48 de 50
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 35-mejora-continua
```

## Qué observar

1. **El aviso salta el mismo día 7.** La desviación pasa de 0,026 a 0,202 y los fallos, del 2,9 al 22,5 %. La desviación se calcula solo con los mensajes, sin saber si la respuesta fue buena.
2. **Los fallos diarios bailan** entre el 13,1 y el 22,5 % aunque la causa es la misma: cada muestra tiene unas 95 conversaciones. No leas una mejora en la bajada del día 9.
3. **La muestra al azar se acerca a la verdad** (18,2 frente a 19,5 %). La de las quejas da un 73,9 %.
4. **Dos problemas distintos.** El grande es el guion. El pequeño, contestar sin consultar, ya existía antes del día 7 y quedaba escondido en un 2 o 3 % de fallos.
5. **El caso falla antes y pasa después:** 0 de 50 y 50 de 50. La corrección no arregla el otro problema: con guion, las dos versiones aciertan 48 de 50.

## Ejercicios

1. Baja la muestra del 20 al 4 %. Recalcula el límite con ese tamaño. ¿Sigue saltando el aviso el día 7?
2. Cambia el tráfico para que, desde el día 7, suban las preguntas de envío del 40 al 70 % y los códigos no cambien. ¿Hay aviso? ¿Hay más fallos?
3. Convierte en caso el segundo grupo. ¿Qué compruebas: el texto o que haya una llamada a la herramienta?
4. Escribe en diez líneas el análisis sin culpables del cambio del formulario, con dos acciones comprobables.

### Preguntas de reflexión

- **¿Por qué el caso conserva «A1001» y no el código original del cliente?** Porque lo que provoca el fallo es la forma, sin guion, y no el número. Así no se guarda el pedido de nadie.
- **¿Habría servido revertir el agente?** No: la versión anterior tampoco entendía los códigos sin guion. El cambio vino de fuera. Lo rápido era restaurar el formulario.
- **¿Por qué no incluir en los casos las 122 conversaciones del grupo?** Porque todas prueban lo mismo y dominarían la nota del conjunto.
