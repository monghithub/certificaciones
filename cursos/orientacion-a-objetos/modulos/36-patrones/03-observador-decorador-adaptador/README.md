# Observador, decorador y adaptador

## Objetivos de aprendizaje

- **3.6.3** Aplicar los patrones observador, decorador y adaptador.

## Observador

**Problema:** cuando ocurre algo (se cobra una venta), varias partes deben reaccionar (contabilidad, fidelización), y el emisor no debería depender de ellas.

**Solución:** el emisor guarda una lista de suscriptores y los avisa a todos. Quien quiera reaccionar se suscribe.

```java pestaña
interface Suscriptor {
    void cobrado(int importe);
}

class Caja {
    private final List<Suscriptor> suscriptores = new ArrayList<>();
    void suscribir(Suscriptor s) { suscriptores.add(s); }
    void cobrar(int importe, Descuento d) {
        int total = d.aplicar(importe);
        suscriptores.forEach(s -> s.cobrado(total));
    }
}

caja.suscribir(total -> System.out.println("Contabilidad: " + total));
```

```python pestaña
class Caja:
    def __init__(self) -> None:
        self._suscriptores: list[Callable[[int], None]] = []
    def suscribir(self, suscriptor: Callable[[int], None]) -> None:
        self._suscriptores.append(suscriptor)
    def cobrar(self, importe: int, descuento: Descuento) -> None:
        total = descuento.aplicar(importe)
        for s in self._suscriptores:
            s(total)

caja.suscribir(lambda total: print(f"Contabilidad: {total}"))
```

Cuidado: los suscriptores se ejecutan uno tras otro y uno que falle puede cortar a los siguientes; y un suscriptor que nunca se da de baja mantiene vivo su objeto.

## Decorador

**Problema:** quieres añadir comportamientos opcionales y combinables (tope de descuento, registro, reintentos) sin una subclase por cada combinación.

**Solución:** una clase con la **misma interfaz** que **envuelve** a otro objeto, añade su parte y delega el resto:

```java
class DescuentoConTope implements Descuento {
    private final Descuento envuelto;
    private final int tope;
    // ...
    public int aplicar(int importe) {
        int conDescuento = envuelto.aplicar(importe);
        return Math.max(conDescuento, importe - tope);   // nunca descuenta más del tope
    }
}

new DescuentoConTope(FabricaDeDescuentos.para("rebajas"), 1000)
```

Los decoradores se apilan: `new ConRegistro(new DescuentoConTope(...))`. No confundir con los **decoradores de Python** (`@property`, `@dataclass`): son una construcción del lenguaje que envuelve funciones o clases al definirlas. Comparten la idea de «envolver», pero no son el patrón.

## Adaptador

**Problema:** una biblioteca ajena hace lo que necesitas, pero con otra interfaz (`mandarMensaje(texto, telefono)` en lugar de `enviar(destino, texto)`).

**Solución:** una clase que cumple **tu** interfaz y traduce las llamadas a la ajena:

```java pestaña
class CanalMensajeria implements Canal {
    private final ClienteMensajeria cliente;      // la biblioteca ajena
    CanalMensajeria(ClienteMensajeria cliente) { this.cliente = cliente; }
    @Override
    public void enviar(String destino, String texto) {
        cliente.mandarMensaje(texto, destino);    // traduce la llamada
    }
}
```

```python pestaña
class CanalMensajeria:
    def __init__(self, cliente: ClienteMensajeria) -> None:
        self._cliente = cliente                   # la biblioteca ajena
    def enviar(self, destino: str, texto: str) -> None:
        self._cliente.mandar_mensaje(texto, destino)   # traduce la llamada
```

Así el resto del programa sigue dependiendo de `Canal`, y cambiar de proveedor es escribir otro adaptador.

```mermaid
flowchart LR
    A["🔔 <b>Avisador</b>"] -->|"usa"| C["📜 <b>Canal</b><br/>tu interfaz"]
    AD["🔌 <b>CanalMensajeria</b><br/>adaptador"] -.->|"cumple"| C
    AD -->|"traduce a"| B["📦 <b>ClienteMensajeria</b><br/>biblioteca ajena"]
    class A accion
    class C aviso
    class AD proceso
    class B servicio
```

```nodos
A:
  titulo: Avisador
  texto: Solo conoce la interfaz Canal.
C:
  concepto: interfaz
  texto: La interfaz propia. No cambia al cambiar de proveedor.
AD:
  titulo: Adaptador
  texto: Cumple Canal y traduce cada llamada a la biblioteca ajena.
B:
  titulo: Biblioteca ajena
  texto: Hace el trabajo con su propia interfaz, que no controlas.
```

## Puntos clave

- Observador: el emisor avisa a sus suscriptores sin conocerlos; vigila los fallos y las bajas.
- Decorador: envuelve un objeto con la misma interfaz para añadir comportamiento combinable.
- Los decoradores de Python (`@`) son otra cosa, aunque compartan la idea de envolver.
- Adaptador: hace que una clase ajena cumpla tu interfaz traduciendo las llamadas.
- Los tres se apoyan en composición e interfaces.

## Referencias

- En «Informática Básica»: [Patrones estructurales](/c/informatica-basica/modulo/02-patrones-de-diseno/03-estructurales) y [de comportamiento](/c/informatica-basica/modulo/02-patrones-de-diseno/04-comportamiento).
- Documentación de Python, glosario: [decorator](https://docs.python.org/3/glossary.html#term-decorator).
