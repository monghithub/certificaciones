class Animal {
    String nombre;

    Animal(String nombre) {
        this.nombre = nombre;
    }

    String hablar() {
        return "...";
    }

    String presentarse() {
        return "Soy " + nombre + " y digo " + hablar();
    }
}

class Perro extends Animal {
    Perro(String nombre) {
        super(nombre);
    }

    @Override
    String hablar() {
        return "¡guau!";
    }
}

class Gato extends Animal {
    Gato(String nombre) {
        super(nombre);
    }

    @Override
    String hablar() {
        return "¡miau!";
    }

    @Override
    String presentarse() {
        return super.presentarse() + " y ronroneo";
    }
}

void main() {
    var toby = new Perro("Toby");
    var misi = new Gato("Misi");
    var burbuja = new Animal("Burbuja");
    IO.println(toby.presentarse());
    IO.println(misi.presentarse());
    IO.println(burbuja.presentarse());

    IO.println(toby instanceof Animal);
    IO.println(Perro.class.getSuperclass().getSimpleName());
    IO.println(Animal.class.getSuperclass().getSimpleName());
}
