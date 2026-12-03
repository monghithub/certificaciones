interface Volador {
    String volar();
}

abstract class Animal {
    String nombre;

    Animal(String nombre) {
        this.nombre = nombre;
    }

    abstract String sonido();

    String presentarse() {
        return nombre + " dice " + sonido();
    }
}

class Pajaro extends Animal implements Volador {
    Pajaro(String nombre) {
        super(nombre);
    }

    @Override
    String sonido() {
        return "¡pío!";
    }

    @Override
    public String volar() {
        return nombre + " vuela batiendo las alas";
    }
}

class Avion implements Volador {
    @Override
    public String volar() {
        return "El avión vuela con sus motores";
    }
}

void exhibicion(List<Volador> voladores) {
    for (Volador volador : voladores) {
        IO.println(volador.volar());
    }
}

void main() {
    var pipo = new Pajaro("Pipo");
    IO.println(pipo.presentarse());
    exhibicion(List.of(pipo, new Avion()));
}
