# Trampas habituales del módulo 01

| Objetivo | Trampa | Lo correcto |
|---|---|---|
| 1.1.1 | Confundir Región con zona de disponibilidad | La Región es la ubicación geográfica y contiene varias zonas (al menos tres); la zona es uno o más centros de datos |
| 1.1.1 | Memorizar el número de Regiones | Cambia y las páginas no coinciden; el examen pregunta por los conceptos |
| 1.1.2 | «Muchos servidores en una zona dan alta disponibilidad» | Hay que repartirlos entre varias zonas de disponibilidad |
| 1.1.2 | Elasticidad = escalabilidad | La elasticidad crece **y decrece** automáticamente con la demanda |
| 1.2.1 | Recordar solo cinco pilares | Son seis: la sostenibilidad también es un pilar |
| 1.2.2 | Confundir fiabilidad con eficiencia del rendimiento | Fiabilidad: funcionar bien y recuperarse; rendimiento: usar el recurso adecuado con eficiencia |
| 1.2.2 | Apagar entornos de pruebas = sostenibilidad | Lo que el enunciado busque decide: si es pagar menos, optimización de costes |
| 1.3.1 | Confundir perspectivas del CAF con pilares del Well-Architected | El CAF trata de adoptar la nube como organización; el Well-Architected, de diseñar una carga de trabajo |
| 1.3.1 | Formación y cultura = perspectiva de negocio | Es la perspectiva de personas |
| 1.3.2 | Elegir refactor para migrar rápido | Rápido y con poco riesgo: rehost (o relocate); refactor es el más complejo |
| 1.3.2 | Confundir repurchase con replatform | Repurchase cambia a otro producto (SaaS); replatform mueve con pequeñas optimizaciones |
| 1.3.2 | Proponer Migration Hub o Application Discovery Service a un cliente nuevo | Están cerrados a clientes nuevos; AWS remite a AWS Transform |
| 1.3.2 | Usar AWS SCT para mover los datos | SCT convierte el esquema; DMS mueve y replica los datos |
| 1.4.1 | «La nube elimina todos los costes» | Cambia gasto fijo por variable; el consumo hay que gestionarlo |
| 1.4.2 | Comparar solo el precio del hardware | El TCO incluye instalaciones, energía, espacio, licencias, soporte y personal |
| 1.4.3 | «Cualquier licencia local vale en AWS» | BYOL depende de las condiciones del fabricante; si no, licencia incluida |
| 1.4.4 | Ajustar el tamaño mirando solo la media | Hay que mirar también los picos |
| 1.4.5 | Automatizar solo sirve para ir rápido | También da coherencia, control de cambios y ahorro |
| 1.4.6 | Confundir economías de escala con elasticidad | Escala: el proveedor es más barato por su tamaño; elasticidad: tu capacidad sigue a tu demanda |
