## Decisiones

- **Índice en memoria propio, sin motores externos.** Se crea al cargar el contenido: un registro por encabezado, con módulo, sección, ancla, ruta de encabezados y texto plano del apartado. El texto se normaliza sin tildes y en minúsculas. Un curso grande, como Informática Básica con 210 lecciones, cabe holgadamente.
- **Orden de los resultados:** primero las coincidencias en el encabezado, después por número de apariciones, y de ahí en el orden del curso. Se muestran como mucho 50 resultados.
- **Fragmento:** unos 160 caracteres alrededor de la primera coincidencia. Se escapa el HTML y se resalta con `<mark>`.
- **Sinónimos:** si la consulta coincide con un término o un alias del glosario, se buscan también sus otras formas.
- **Seguridad:** la consulta se limita a 100 caracteres y nunca se interpreta como expresión regular.
