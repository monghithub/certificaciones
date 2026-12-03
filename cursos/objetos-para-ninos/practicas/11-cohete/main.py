def saludar(nombre):
    print("¡Hola, " + nombre + "! Despegamos.")


saludar("Lía")

cuenta = 3
while cuenta > 0:
    print("Cuenta atrás: " + str(cuenta))
    cuenta = cuenta - 1

for planeta in range(1, 4):
    if planeta == 2:
        print("Planeta " + str(planeta) + ": ¡aquí hay agua!")
    else:
        print("Planeta " + str(planeta) + ": solo rocas")
print("¡Misión cumplida!")
