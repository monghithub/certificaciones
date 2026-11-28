# Índices en MongoDB

## Objetivos de aprendizaje

- **3.1** Leer un plan de ejecución con `explain`.
- **3.2** Diseñar índices compuestos con la regla ESR.
- **3.3** Entender la regla del prefijo y el coste de los índices.

## Leer un plan

Consulta del laboratorio, sobre 200 000 pedidos: los pedidos pagados de un cliente, del más reciente al más antiguo.

```python
db.pedidos.find({"cliente_id": 4242, "estado": "pagado"}).sort("fecha", -1).limit(20).explain()
```

`explain()` devuelve el plan ganador y cuánto trabajo hizo. Sin índices:

```text
SORT <- COLLSCAN | examinados: 200000 docs, 0 claves | 48 ms
```

- **COLLSCAN**: recorrió **toda** la colección.
- **SORT**: ordenó en memoria después.
- Leyó 200 000 documentos para devolver 7.

## Índices

Con un índice sobre `cliente_id`:

```text
SORT <- FETCH <- IXSCAN | examinados: 9 docs, 9 claves | 0 ms
```

**IXSCAN** recorre el índice y solo trae (**FETCH**) los 9 pedidos del cliente. Todavía filtra el estado y ordena en memoria, pero sobre 9 documentos.

## La regla ESR

Para índices compuestos, MongoDB recomienda ordenar los campos así:

1. **E**quality: los campos de **igualdad** (`cliente_id`, `estado`).
2. **S**ort: los de **ordenación** (`fecha`).
3. **R**ange: los de **rango** (`total > 100`), al final.

```python
db.pedidos.create_index([("cliente_id", 1), ("estado", 1), ("fecha", -1)])
```

```text
LIMIT <- FETCH <- IXSCAN | examinados: 7 docs, 7 claves | 1 ms
```

Ahora examina **exactamente** los 7 pedidos que devuelve y **desaparece el SORT**: el índice ya los entrega ordenados por fecha.

## El prefijo

Un índice compuesto sirve para consultas que usan sus **campos iniciales**. El índice `(cliente_id, estado, fecha)` vale para `cliente_id`, para `cliente_id + estado` y para los tres. Pero **no** para `estado` solo:

```text
find({"estado": "pagado"}).sort("fecha", -1)
SORT <- COLLSCAN | examinados: 200000 docs, 0 claves | 49 ms
```

Igual que una guía telefónica ordenada por apellido y nombre no ayuda a buscar por nombre. Si esa consulta importa, necesita su propio índice.

## El coste de los índices

Cada índice acelera lecturas y **frena escrituras**: cada inserción o actualización debe actualizar todos los índices afectados, y ocupan memoria. Indexa para las **consultas reales y frecuentes**, revisa los que no se usan (`$indexStats`) y comprueba los planes con `explain`, no a ojo.

## Puntos clave

- `explain` muestra el plan: COLLSCAN recorre todo; IXSCAN usa un índice; SORT ordena en memoria.
- Sin índice: 200 000 documentos examinados para devolver 7; con el índice adecuado, 7.
- ESR: igualdad, luego ordenación, luego rango. Bien ordenado, el índice elimina el SORT.
- Un índice compuesto solo sirve para consultas sobre su prefijo.
- Cada índice frena las escrituras: crea los que justifiquen las consultas reales.

## Referencias

- MongoDB, [Explain results](https://www.mongodb.com/docs/manual/reference/explain-results/).
- MongoDB, [Compound indexes](https://www.mongodb.com/docs/manual/core/indexes/index-types/index-compound/).
- MongoDB, [The ESR (Equality, Sort, Range) guideline](https://www.mongodb.com/docs/manual/tutorial/equality-sort-range-guideline/).
