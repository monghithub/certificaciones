## Decisiones

- **El objetivo se obtiene del contenido.** `IntentoRespuesta` guarda el dominio y la tarea, pero no el objetivo. Se obtiene con `contenido.preguntas[pid]["objetivo"]`. Las preguntas retiradas no cuentan.
- **Ventana de las últimas 10 respuestas por objetivo.** Así refleja el nivel actual y no arrastra los fallos del principio.
- **Qué preguntas cuentan:** las de repaso y las de examen. Las del simulacro solo cuentan en el estado, porque son las que mejor miden, pero no se usan para practicar el objetivo.
- **Lista de objetivos:** sale de los mapas de cobertura de los README, que la CI ya obliga a cuadrar con `fuentes/`. La descripción es la segunda columna, en español; `fuentes/` está en inglés en los cursos de AWS. Los cursos sin objetivos oficiales, como los de temario propio, muestran su propia lista si la tienen y, si no, no muestran la sección.
- **Umbrales:** flojo por debajo del 70 % y dominado con al menos el 80 % y 4 respuestas. Se explica que son orientativos, porque AWS no publica cortes por objetivo.
