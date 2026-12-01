#Ejercicio 8
#Escribe un programa que pida el límite inferior y superior de un intervalo. Si el límite
#inferior es mayor que el superior lo tiene que volver a pedir. A continuación, se van
#introduciendo números hasta que introduzcamos el 0. Cuando termine el programa dará
#las siguientes informaciones:
# La suma de los números que están dentro del intervalo (intervalo abierto).
# Cuantos números están fuera del intervalo.
# He informa si hemos introducido algún número igual a los límites del intervalo.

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