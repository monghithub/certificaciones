class Instrumento {
    String nombre() {
        return "El instrumento";
    }

    String tocar() {
        return "...";
    }
}

class Tambor extends Instrumento {
    @Override
    String nombre() {
        return "El tambor";
    }

    @Override
    String tocar() {
        return "¡Pom, pom!";
    }
}

class Flauta extends Instrumento {
    @Override
    String nombre() {
        return "La flauta";
    }

    @Override
    String tocar() {
        return "¡Fiu, fiu!";
    }
}

class Guitarra extends Instrumento {
    @Override
    String nombre() {
        return "La guitarra";
    }

    @Override
    String tocar() {
        return "¡Tlan, tlan!";
    }
}

void main() {
    List<Instrumento> orquesta = List.of(new Tambor(), new Flauta(), new Guitarra());
    for (Instrumento instrumento : orquesta) {
        IO.println(instrumento.nombre() + " hace " + instrumento.tocar());
    }
}
