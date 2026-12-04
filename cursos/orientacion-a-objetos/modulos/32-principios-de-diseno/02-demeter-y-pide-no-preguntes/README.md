# Deméter y «pide, no preguntes»

## Objetivos de aprendizaje

- **3.2.2** Aplicar la ley de Deméter y «pide, no preguntes».

## El problema de las cadenas

```java
// El pedido decide los gastos de envío mirando dentro del cliente y de su dirección
if (pedido.getCliente().getDireccion().getCiudad().equals("Zaragoza")) { ... }
```

Esta línea conoce cuatro clases y su estructura interna. Si la dirección cambia (por ejemplo, la ciudad pasa a ser un objeto `Municipio`), hay que tocar todas las líneas como esta.

## La ley de Deméter

Un método solo debería enviar mensajes a:

1. su propio objeto (`this`, `self`);
2. sus atributos;
3. sus parámetros;
4. los objetos que crea.

**No** a los objetos que esos le devuelven. Se resume como «habla solo con tus amigos» o «un solo punto». La cadena de arriba la incumple tres veces.

## «Pide, no preguntes»

La forma de cumplirla es **pedir** al objeto que tiene los datos que haga el trabajo o responda la pregunta concreta, en lugar de **preguntarle** por sus datos para decidir fuera:

```java pestaña
class Cliente {
    boolean viveEn(String ciudad) {            // responde con sus propios datos
        return direccion.ciudad().equals(ciudad);
    }
}

class Pedido {
    int gastosDeEnvio(String ciudadDelAlmacen) {
        if (importe >= 5000) return 0;
        return cliente.viveEn(ciudadDelAlmacen) ? 300 : 700;   // habla con su cliente
    }
}
```

```python pestaña
class Cliente:
    def vive_en(self, ciudad: str) -> bool:     # responde con sus propios datos
        return self._direccion.ciudad == ciudad


class Pedido:
    def gastos_de_envio(self, ciudad_del_almacen: str) -> int:
        if self._importe >= 5000:
            return 0
        return 300 if self._cliente.vive_en(ciudad_del_almacen) else 700   # habla con su cliente
```

Ahora, si la dirección cambia, solo cambia `Cliente.viveEn`.

## Cuándo no aplicarla

- **Objetos de valor y estructuras de datos:** `linea.importe().moneda()` sobre objetos inmutables sin comportamiento no acopla a nada que vaya a cambiar.
- **API fluidas** pensadas para encadenar: `List.of(...).stream().filter(...).map(...)` devuelve siempre objetos del mismo «vocabulario».
- Añadir a una clase un método por cada pregunta posible (`getCiudadDelClienteDelPedido`) es el exceso contrario: los métodos deben tener sentido para el negocio.

## Puntos clave

- Una cadena `a.getB().getC().getD()` acopla al código con la estructura interna de varias clases.
- Ley de Deméter: habla con tu objeto, tus atributos, tus parámetros y lo que creas, no con lo que te devuelven.
- «Pide, no preguntes»: pide al objeto que tiene los datos que decida o responda, en lugar de sacar sus datos.
- No aplica igual a objetos de valor ni a API fluidas.
- No llenes las clases de métodos que solo reenvían preguntas.

## Referencias

- dev.java, [Object-Oriented Programming Concepts](https://dev.java/learn/language/oop/classes/).
- En «Informática Básica»: [Olores de código](/c/informatica-basica/modulo/34-codigo-limpio-y-refactorizacion/02-olores-de-codigo).
