import java.util.List;

record Direccion(String ciudad, String codigoPostal) {
}

class Cliente {
    private final String nombre;
    private final Direccion direccion;

    Cliente(String nombre, Direccion direccion) {
        this.nombre = nombre;
        this.direccion = direccion;
    }

    // Pide, no preguntes: el cliente responde con sus propios datos
    boolean viveEn(String ciudad) {
        return direccion.ciudad().equals(ciudad);
    }

    String nombre() {
        return nombre;
    }
}

class Pedido {
    private final Cliente cliente;
    private final int importe;

    Pedido(Cliente cliente, int importe) {
        this.cliente = cliente;
        this.importe = importe;
    }

    // Deméter: el pedido habla con su cliente, no con la dirección del cliente
    int gastosDeEnvio(String ciudadDelAlmacen) {
        if (importe >= 5000) {
            return 0;
        }
        return cliente.viveEn(ciudadDelAlmacen) ? 300 : 700;
    }

    String describir(String ciudadDelAlmacen) {
        return cliente.nombre() + ": " + importe + " + envío " + gastosDeEnvio(ciudadDelAlmacen);
    }
}

public class Main {
    public static void main(String[] args) {
        Cliente ana = new Cliente("Ana", new Direccion("Zaragoza", "50001"));
        Cliente luis = new Cliente("Luis", new Direccion("Huesca", "22001"));
        for (Pedido p : List.of(new Pedido(ana, 2000), new Pedido(luis, 2000), new Pedido(luis, 6000))) {
            System.out.println(p.describir("Zaragoza"));
        }
    }
}
