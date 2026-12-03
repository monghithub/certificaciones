void main() {
    var hucha = new Hucha("Lía");
    hucha.meter(5);
    hucha.meter(-3);
    hucha.sacar(10);
    hucha.sacar(2);
    IO.println("Monedas: " + hucha.getMonedas());
}
