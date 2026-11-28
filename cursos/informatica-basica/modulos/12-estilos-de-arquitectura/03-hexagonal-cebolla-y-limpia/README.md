# Hexagonal, cebolla y limpia

## Objetivos de aprendizaje

- **3.1** Explicar la idea común: el dominio en el centro y las dependencias hacia dentro.
- **3.2** Comparar el vocabulario de hexagonal, cebolla y limpia.
- **3.3** Decidir cuándo compensan.

## La idea común

Las tres corrigen el problema de las capas: en lugar de que el negocio dependa de la base de datos, **la base de datos depende del negocio**. El dominio define lo que necesita (una interfaz) y la infraestructura lo implementa: **inversión de dependencias**.

```mermaid
flowchart LR
    subgraph CAP["<b>En capas</b>"]
        direction TB
        P1["<b>Presentación</b>"] --> N1["<b>Negocio</b>"] --> D1["<b>Acceso a datos</b>"]
    end
    subgraph INV["<b>Hexagonal, cebolla o limpia</b>"]
        direction TB
        P2["<b>Web</b>"] --> N2["<b>Negocio</b><br/>define interfaces"]
        D2["<b>Base de datos</b><br/>implementa la interfaz"] --> N2
    end
    CAP ~~~ INV
    class P1,P2 componente
    class N1,N2 idea
    class D1,D2 dato
    class N2 foco
```

```nodos
CAP:
  concepto: arquitectura-en-capas
P1:
  titulo: Presentación
  texto: Depende del negocio, que está debajo.
N1:
  titulo: Negocio en capas
  texto: Depende del acceso a datos. Cambiar la base de datos o probar sin ella obliga a tocar el negocio.
D1:
  titulo: Acceso a datos
  texto: La capa de abajo, de la que acaba dependiendo todo.
INV:
  concepto: regla-dependencia
P2:
  titulo: Web
  texto: Adaptador de entrada. Depende del negocio.
N2:
  titulo: Negocio en el centro
  texto: No depende de nada exterior. Declara lo que necesita (un puerto o interfaz) y la infraestructura lo implementa. Es la inversión de dependencias.
D2:
  titulo: Base de datos
  texto: Ahora la flecha apunta hacia dentro, al negocio. Se puede sustituir por una implementación en memoria en las pruebas.
```

- **Hexagonal** (Alistair Cockburn, puertos y adaptadores): la aplicación en el centro, con **puertos** que los **adaptadores** implementan o usan. Tiene su propio tema.
- **Cebolla** (Jeffrey Palermo, 2008): capas concéntricas con el modelo de dominio en el centro. Su regla: el código puede depender de capas **más centrales**, nunca de las exteriores; todo el acoplamiento va hacia el centro.
- **Limpia** (Robert C. Martin, 2012): círculos de **entidades**, **casos de uso**, **adaptadores de interfaz** y **frameworks y drivers**. Su **regla de dependencia**: las dependencias del código fuente solo apuntan hacia dentro.

## Mismo fondo, distinto vocabulario

| | Hexagonal | Cebolla | Limpia |
|---|---|---|---|
| Centro | Aplicación y dominio | Modelo de dominio | Entidades |
| Lógica de aplicación | Detrás de los puertos de entrada | Servicios de aplicación | Casos de uso |
| Traducción con el exterior | Adaptadores | Infraestructura e interfaz | Adaptadores de interfaz |
| Tecnología | Fuera de los adaptadores | Anillo exterior | Frameworks y drivers |
| Regla | El dominio no conoce los adaptadores | Acoplamiento hacia el centro | Dependencias hacia dentro |

En la práctica son **la misma idea** con nombres distintos. Discutir cuál usar sirve de poco; lo que importa es cumplir la regla de dependencia, y comprobarla (lección 2).

## Cuándo compensan

Compensan cuando hay **lógica de negocio** que proteger y que probar sin infraestructura, y cuando la tecnología puede cambiar (otra base de datos, otro proveedor). Cuestan más interfaces, más objetos y más traducciones.

No compensan en un CRUD sin reglas, un *script* o un prototipo: ahí unas capas sencillas, o incluso una sola, son más claras. Se puede empezar simple y extraer puertos cuando aparezca la necesidad.

## Puntos clave

- Hexagonal, cebolla y limpia invierten la dependencia de las capas: la infraestructura depende del dominio.
- Cebolla: acoplamiento hacia el centro. Limpia: la regla de dependencia apunta hacia dentro.
- Son la misma idea con distinto vocabulario: lo importante es cumplir y comprobar la regla.
- Compensan con lógica de negocio que proteger; en un CRUD, sobran.

## Referencias

- Alistair Cockburn, [Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture).
- Jeffrey Palermo, [The Onion Architecture, part 1](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/).
- Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html).
