inferior = int(input("Introduce el limite inferior: "))
superior = int(input("Introduce el limite superior: "))

while inferior > superior:
    print("El limite inferior no puede ser mayor")
    inferior = int(input("Introduce el limite inferior: "))
    superior = int(input("Introduce el limite superior: "))

suma = 0
fuera = 0
limites = False

numero = int(input("Introduce un numero (0 para terminar): "))

while numero != 0:

    if numero > inferior and numero < superior:
        suma = suma + numero

    elif numero < inferior or numero > superior:
        fuera = fuera + 1

    else:
        limites = True

    numero = int(input("Introduce otro numero (0 para terminar): "))

print("Suma dentro del intervalo:", suma)
print("Numeros fuera del intervalo:", fuera)

if limites:
    print("Se ha introducido algun numero igual a los limites")
else:
    print("No se ha introducido ningun numero igual a los limites")