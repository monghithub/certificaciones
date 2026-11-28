# Pruebas de integración y de contrato

## Objetivos de aprendizaje

- **4.1** Probar contra una base de datos real con Testcontainers.
- **4.2** Gestionar el estado de las pruebas de integración.
- **4.3** Explicar qué resuelven las pruebas de contrato entre servicios.

## Por qué probar contra la pieza real

Un fake en memoria no comprueba que el SQL sea correcto, que las restricciones de la base de datos funcionen o que los tipos se conviertan bien. Para eso hay que probar contra **la tecnología real**. Usar un motor distinto en las pruebas (SQLite en lugar de PostgreSQL) esconde diferencias de sintaxis y de comportamiento.

## Testcontainers

**Testcontainers** arranca contenedores Docker desechables desde las propias pruebas. Hay versiones para Java, Python, Go, .NET y otros lenguajes. En Python:

```python
import psycopg
import pytest
from testcontainers.community.postgres import PostgresContainer


@pytest.fixture(scope="module")
def bd():
    with PostgresContainer("postgres:17-alpine", driver=None) as pg:
        with psycopg.connect(pg.get_connection_url()) as c:
            c.execute("CREATE TABLE stock (producto text PRIMARY KEY, "
                      "unidades int NOT NULL CHECK (unidades >= 0))")
            c.commit()
            yield c


def test_no_se_puede_dejar_el_stock_en_negativo(bd):
    bd.execute("INSERT INTO stock VALUES ('libro', 1)")
    bd.commit()
    with pytest.raises(psycopg.errors.CheckViolation):
        bd.execute("UPDATE stock SET unidades = unidades - 2 WHERE producto = 'libro'")
    bd.rollback()
```

Al ejecutarla, Testcontainers descargó la imagen, arrancó PostgreSQL 17 en un puerto libre, la prueba pasó y el contenedor se eliminó al terminar, todo en menos de dos segundos con la imagen ya descargada. En las versiones recientes de la biblioteca para Python, el módulo de PostgreSQL está en `testcontainers.community.postgres`; la ruta antigua `testcontainers.postgres` sigue funcionando, pero avisa de que está obsoleta.

## Estado entre pruebas

Compartir el contenedor entre pruebas (alcance `module` o `session`) ahorra tiempo, pero las pruebas no deben depender de los datos que dejan otras. Opciones:

| Técnica | Cómo |
|---|---|
| Transacción por prueba | Cada prueba trabaja en una transacción que se deshace al final |
| Limpiar al empezar | Vaciar las tablas (`TRUNCATE`) en una fixture |
| Datos únicos | Cada prueba crea sus propios datos con identificadores únicos |

## Pruebas de contrato

Con varios servicios, la pregunta es: si el equipo de pagos cambia su API, ¿se rompe el servicio de pedidos? Las pruebas de extremo a extremo lo detectan, pero son lentas y exigen desplegarlo todo junto. Las **pruebas de contrato** lo comprueban por separado:

1. El **consumidor** (pedidos) define, en sus pruebas, las peticiones que hace y las respuestas que espera. Eso es el **contrato**.
2. El **proveedor** (pagos) ejecuta ese contrato contra su código en su propia integración continua.
3. Si el proveedor cambia algo que el consumidor usa, falla **su** prueba antes de desplegar.

```mermaid
sequenceDiagram
    participant PED as Pedidos (consumidor)
    participant CON as Contrato
    participant PAG as Pagos (proveedor)
    PED->>CON: sus pruebas generan las peticiones y respuestas esperadas
    CON->>PAG: se ejecuta en la integración continua del proveedor
    alt el proveedor cumple
        PAG-->>CON: verde: puede desplegar
    else cambió algo que el consumidor usa
        PAG-->>CON: falla su prueba, antes de desplegar
    end
```

```nodos
PED:
  titulo: Consumidor
  texto: Define en sus pruebas qué peticiones hace y qué respuestas espera.
CON:
  concepto: prueba-de-contrato
PAG:
  titulo: Proveedor
  texto: Comprueba el contrato contra su código sin desplegar el consumidor. Herramienta habitual, Pact.
```

La herramienta más conocida para este enfoque guiado por el consumidor es **Pact**. Martin Fowler describe además las pruebas que comprueban que un doble de un servicio externo sigue comportándose como el servicio real.

## Puntos clave

- Prueba la persistencia contra el motor real; otro motor esconde diferencias.
- Testcontainers arranca contenedores desechables desde las pruebas; en Python, `testcontainers.community.postgres`.
- Si compartes el contenedor, aísla los datos: transacción por prueba, limpieza o datos únicos.
- Las pruebas de contrato comprueban que consumidor y proveedor siguen de acuerdo sin desplegarlos juntos; Pact es la herramienta más conocida.

## Referencias

- [Testcontainers](https://testcontainers.com/) y su [documentación para Python](https://testcontainers-python.readthedocs.io/en/latest/).
- Martin Fowler, [Contract Test](https://martinfowler.com/bliki/ContractTest.html).
- [Pact](https://docs.pact.io/).
