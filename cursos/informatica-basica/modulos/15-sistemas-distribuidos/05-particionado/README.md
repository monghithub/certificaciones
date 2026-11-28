# Particionado

## Objetivos de aprendizaje

- **5.1** Distinguir el particionado por rangos del particionado por hash.
- **5.2** Medir cuántas claves se mueven al añadir un nodo con `hash % N` y con hashing consistente.
- **5.3** Explicar para qué sirven los nodos virtuales.
- **5.4** Elegir la clave de partición para evitar particiones calientes.

Las pruebas son una simulación en Python con 100 000 claves y nodos de 4 a 5.

## Repartir los datos

Replicar copia **los mismos datos** en varios nodos; **particionar** (o *sharding*) reparte datos **distintos** entre nodos, para que quepan más o se atiendan más peticiones. Se suelen combinar: cada partición tiene sus réplicas.

| Forma | Cómo asigna | Ventaja | Riesgo |
|---|---|---|---|
| **Por rangos** | `A–F` al nodo 1, `G–M` al nodo 2… | Consultas por rango eficientes | Puntos calientes: si la clave es una fecha, todas las escrituras de hoy van al mismo nodo |
| **Por hash** | El hash de la clave decide el nodo | Reparto uniforme | Las consultas por rango tocan todos los nodos |

## hash % N

La forma ingenua de repartir por hash es `nodo = hash(clave) % N`. Funciona hasta que cambia N. Al pasar de 4 nodos a 5:

```text
hash % N: se mueven 80.2% de las claves
```

Cuatro de cada cinco claves cambian de nodo: hay que mover casi todos los datos, o en una caché, perder casi todos los aciertos de golpe.

## Hashing consistente

Los nodos y las claves se colocan en un **anillo** de valores de hash, y cada clave pertenece al primer nodo que encuentra avanzando por el anillo:

```mermaid
flowchart LR
    K["<b>usuario:42</b>"]
    H["<b>hash</b><br/>posición en el anillo"]
    A["<b>Avanzar por el anillo</b>"]
    N["<b>Primer nodo encontrado</b><br/>dueño de la clave"]
    K --> H --> A --> N
    class K dato
    class H proceso
    class A accion
    class N componente
    class A foco
```

```nodos
K:
  titulo: Clave
  texto: La clave de partición, por ejemplo el identificador del usuario.
H:
  titulo: Hash
  texto: Lleva la clave a una posición del anillo. Los nodos también tienen sus posiciones.
A:
  concepto: hashing-consistente
N:
  titulo: Dueño
  texto: Al añadir un nodo, solo cambian de dueño las claves del tramo que el nuevo ocupa.
```

Al añadir un nodo, solo se mueven las claves del tramo que ocupa el nuevo:

```text
hashing consistente (100 nodos virtuales): se mueven 21.8%
```

Lo ideal al pasar de 4 a 5 nodos es mover 1/5 de las claves, el 20 %, que es lo que le toca al nodo nuevo. Cassandra usa este esquema con **tokens** en el anillo, y su documentación lo contrasta con el reparto ingenuo, que «puede invalidar casi todas las asignaciones».

## Nodos virtuales

Con un solo punto por nodo, el azar del hash deja tramos muy desiguales:

```text
con 1 punto por nodo:  {'n0': 22595, 'n1': 17529, 'n2': 9907, 'n3': 8514, 'n4': 41455}
con 100 por nodo:      {'n0': 19978, 'n1': 18500, 'n2': 19066, 'n3': 20687, 'n4': 21769}
```

Con un punto, `n4` tenía casi cinco veces más claves que `n3`. Con 100 **nodos virtuales** por nodo físico, todos quedan cerca de 20 000. Además, cuando un nodo cae, sus tramos se reparten entre muchos nodos y no recaen todos en su vecino. A un nodo más potente se le pueden dar más nodos virtuales.

## La clave de partición

El reparto uniforme de claves no garantiza un reparto uniforme de **carga**:

- **Clave con poca variedad:** particionar los pedidos por país deja España en un nodo saturado y Andorra en otro casi vacío.
- **Clave caliente:** si un usuario famoso recibe millones de lecturas, su partición se satura aunque haya pocas claves. Se le puede añadir un sufijo aleatorio y repartirlo en varias, a costa de leer de todas.
- **Consultas que cruzan particiones:** si se consulta a menudo por algo que no es la clave, cada consulta toca todos los nodos.

Es la misma decisión que la clave de los mensajes en Kafka o la clave de partición en un tema de NoSQL: se elige pensando en **cómo se accede** a los datos.

## Puntos clave

- Replicar copia los mismos datos; particionar reparte datos distintos. Se combinan.
- Por rangos favorece las consultas por rango, pero crea puntos calientes con claves secuenciales.
- Con `hash % N`, añadir un nodo a 4 movió el 80 % de las claves.
- Con hashing consistente se movió el 21,8 %, cerca del 20 % ideal.
- Los nodos virtuales equilibran el reparto: con un punto por nodo, uno tenía casi cinco veces más claves que otro.
- Elige la clave de partición por cómo se accede a los datos y vigila las claves calientes.

## Referencias

- DeCandia y otros, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) (2007).
- Apache Cassandra, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html).
