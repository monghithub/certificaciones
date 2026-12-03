class Helado {
    String sabor;
    int bolas;

    Helado(String sabor, int bolas) {
        this.sabor = sabor;
        this.bolas = bolas;
    }

    void ponerBola() {
        bolas = bolas + 1;
    }

    String describir() {
        return "Helado de " + sabor + " con " + bolas + " bolas";
    }
}

void main() {
    var deLia = new Helado("fresa", 1);
    var deTeo = new Helado("chocolate", 2);
    deLia.ponerBola();
    IO.println(deLia.describir());
    IO.println(deTeo.describir());

    var deSuHermana = deLia;   // otra etiqueta para el mismo helado
    deSuHermana.ponerBola();
    IO.println(deLia.describir());

    Helado postre = null;      // etiqueta vacía: no apunta a ningún helado
    if (postre == null) {
        IO.println("Todavía no hay postre");
    }
}
