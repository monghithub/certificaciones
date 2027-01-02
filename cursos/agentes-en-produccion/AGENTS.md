# Reglas del curso «Agentes de IA en producción»

Completan las reglas comunes de [AGENTS.md](../../AGENTS.md). Propuesta: `openspec/changes/curso-agentes-en-produccion`.

## Temario y fuentes

- **No hay guía oficial de examen.** `fuentes/dominio-N.md` es el temario propio de cada bloque. La tarea `N.M` corresponde al módulo `NM-*`, y cada objetivo `N.M.K`, a una lección de teoría.
- **Fuentes:** especificaciones, documentación oficial y publicaciones de los autores de cada técnica. Se citan con fecha de consulta cuando el dato pueda cambiar. Las publicaciones de un proveedor se atribuyen («Anthropic recomienda…»), no se presentan como norma.
- **Precios:** ficticios y marcados como tales. No se citan tarifas reales.

## Caso común

Todo el curso sigue a **Nara**, el agente de atención al cliente de **Tienda Alameda**, una tienda en línea inventada. Consulta pedidos, busca en las políticas de la tienda y tramita devoluciones.

## Relación con «Informática Básica»

Los módulos 32 (observabilidad), 35 (LLM, RAG y agentes), 36 (contexto de código), 37 (seguridad de la IA) y 40 (agentes y MCP) ya explican los fundamentos. Aquí se enlazan con la ruta de la consola (`/c/informatica-basica/modulo/<módulo>/<lección>`) y solo se profundiza en lo que hace falta para producción.

## Prácticas

- **Python 3.15** (`python:3.15.2-slim`) y solo biblioteca estándar. Código con anotaciones de tipos.
- Cada módulo termina con una lección de práctica. Su código está en `practicas/<módulo>/main.py` y su salida, en `salida.txt`. `practicas/ejecutar.sh` la ejecuta sin red y la compara.
- `practicas/comun/laboratorio/` es la biblioteca común: modelos, herramientas, tienda y agente. No se copia en las lecciones.
- La salida debe ser **repetible**: azar con semilla, reloj simulado y nada que dependa de la máquina.
- `real.py` (opcional) repite la idea con un modelo de Ollama y se lanza con `practicas/con-ollama.sh <módulo>`. Su salida se muestra con el modelo, la fecha y el aviso de que varía. No se compara.
- `practicas/incrustar.py` copia código y salida en la lección, entre las marcas `practica:`. No se editan a mano.

## Preguntas

Cada módulo reserva un tramo de ids: el módulo `NM` usa `DN-` desde `(M-1)*20+1` hasta `M*20`, y `RNM-001` en adelante.
