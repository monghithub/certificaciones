# Modelado de documentos

## Objetivos de aprendizaje

- **2.1** Modelar según los patrones de acceso.
- **2.2** Decidir entre embeber y referenciar.
- **2.3** Validar el esquema de una colección.
- **2.4** Agregar y unir datos con la tubería de agregación.

## Modelar por accesos

En relacional se normaliza primero y se consulta después. En documentos se empieza por la pregunta: **¿qué se lee y se escribe junto?** Un pedido del laboratorio:

```json
{
  "_id": 1,
  "cliente_id": 4242,
  "estado": "pagado",
  "fecha": "2026-03-14T10:20:00Z",
  "total": 33.71,
  "lineas": [
    {"producto": "p37", "cantidad": 2},
    {"producto": "p75", "cantidad": 1}
  ]
}
```

Las líneas van **dentro** del pedido: se crean con él, se leen con él y no tienen sentido sin él. Una sola lectura trae todo, sin joins.

## Embeber o referenciar

| Embeber | Referenciar |
|---|---|
| Relación «contiene» (pedido → líneas) | Entidades con vida propia (cliente, producto) |
| Se lee junto casi siempre | Se lee por separado a menudo |
| Pocos elementos, con límite | Crece sin límite (los comentarios de un vídeo viral) |
| Cambia poco o se actualiza junto | Se actualiza a menudo y desde muchos sitios |

Un documento de MongoDB debe ser **menor de 16 MiB**: una lista que crece sin límite acabará rompiéndolo, y antes de eso hará lentas las escrituras.

Embeber es **desnormalizar**: si se copia el nombre del producto en cada línea, cambiarlo exige actualizar muchos pedidos. A veces es justo lo que se quiere (el pedido conserva el nombre y el precio **del momento de la compra**); otras, es mejor referenciar.

Una ventaja importante: una actualización de **un solo documento es atómica**. En el laboratorio, añadir una línea y sumar su importe en la misma operación:

```python
db.pedidos.update_one({"_id": 1}, {"$push": {"lineas": {"producto": "p9", "cantidad": 1}},
                                   "$inc": {"total": 9.5}})
# total: 33.71 → 43.21, líneas: 2 → 3
```

Modelar para que cada operación toque un solo documento evita muchas transacciones (MongoDB las admite entre documentos, pero son más caras).

## Validación de esquema

«Sin esquema» no significa «sin reglas». MongoDB valida con JSON Schema:

```python
db.create_collection("clientes", validator={"$jsonSchema": {
    "bsonType": "object", "required": ["nombre", "email"],
    "properties": {"nombre": {"bsonType": "string"},
                   "email": {"bsonType": "string", "pattern": "^.+@.+$"}},
}})
db.clientes.insert_one({"_id": 2, "nombre": "Luis"})
# WriteError: Document failed validation
```

El esquema siempre existe: si no lo controla la base, lo arrastra el código que lee los datos.

## Agregación

La **tubería de agregación** encadena etapas. Los tres productos más vendidos en pedidos pagados:

```python
db.pedidos.aggregate([
    {"$match": {"estado": "pagado"}},
    {"$unwind": "$lineas"},
    {"$group": {"_id": "$lineas.producto", "unidades": {"$sum": "$lineas.cantidad"}}},
    {"$sort": {"unidades": -1}},
    {"$limit": 3},
])
# [{'_id': 'p37', 'unidades': 1772}, {'_id': 'p75', 'unidades': 1760}, {'_id': 'p28', 'unidades': 1749}]  (199 ms)
```

Y `$lookup` une con otra colección, como un join:

```python
{"$lookup": {"from": "clientes", "localField": "cliente_id", "foreignField": "_id", "as": "cliente"}}
# [{'_id': 1, 'total': 33.71, 'cliente': [{'nombre': 'Ana'}]}]
```

Existe, pero si tus consultas principales necesitan `$lookup` constantemente, probablemente el modelo (o la elección de base) no encaja con tus accesos.

## Puntos clave

- Modela por patrones de acceso: lo que se lee y se escribe junto, junto.
- Embebe lo que se contiene y está acotado; referencia lo que tiene vida propia o crece sin límite (máximo 16 MiB).
- La actualización de un documento es atómica: aprovéchalo.
- Valida el esquema en la base con JSON Schema.
- La agregación transforma y agrupa; abusar de `$lookup` indica un modelo que no encaja.

## Referencias

- MongoDB, [Data modeling](https://www.mongodb.com/docs/manual/data-modeling/).
- MongoDB, [Embedded data](https://www.mongodb.com/docs/manual/data-modeling/embedding/) y [References](https://www.mongodb.com/docs/manual/data-modeling/referencing/).
- MongoDB, [Schema validation](https://www.mongodb.com/docs/manual/core/schema-validation/).
- MongoDB, [Aggregation operations](https://www.mongodb.com/docs/manual/aggregation/).
