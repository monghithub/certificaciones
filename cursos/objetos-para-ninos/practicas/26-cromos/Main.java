record Cromo(String dinosaurio, int numero) {
}

class Album {
    static int albumesCreados = 0;

    String duena;
    List<Cromo> cromos = new ArrayList<>();

    Album(String duena) {
        this.duena = duena;
        albumesCreados = albumesCreados + 1;
    }

    void pegar(Cromo cromo) {
        if (cromos.contains(cromo)) {
            IO.println("¡Repe! " + cromo);
        } else {
            cromos.add(cromo);
        }
    }

    @Override
    public String toString() {
        return "Álbum de " + duena + " con " + cromos.size() + " cromos";
    }
}

void main() {
    var cromo1 = new Cromo("Triceratops", 7);
    var cromo2 = new Cromo("Triceratops", 7);
    IO.println(cromo1 == cromo2);
    IO.println(cromo1.equals(cromo2));

    var deLia = new Album("Lía");
    var deTeo = new Album("Teo");
    deLia.pegar(cromo1);
    deLia.pegar(new Cromo("Diplodocus", 12));
    deLia.pegar(cromo2);
    deTeo.pegar(new Cromo("Estegosaurio", 3));

    IO.println(deLia);
    IO.println(deTeo);
    IO.println("Álbumes creados: " + Album.albumesCreados);
}
