#Ejercicio 2
#Crea una aplicación que permita adivinar un número. La aplicación genera un número
#aleatorio del 1 al 100. A continuación, va pidiendo números y va respondiendo si el
#número a adivinar es mayor o menor que el introducido, además de los intentos que te
#quedan (tienes 10 intentos para acertarlo). El programa termina cuando se acierta el
#número (además te dice en cuantos intentos lo has acertado), si se llega al límite de
#intentos te muestra el número que había generado.

import random

num = random.randint(1, 100)
intentos = 10

while intentos > 0:
    respuesta = int(input("Adivina el numero (1-100): "))
    intentos = intentos - 1

    if respuesta == num:
        print("Has acertado")
        print("Lo has conseguido en", 10 - intentos, "intentos")
        break

    elif respuesta < num:
        print("El numero es mayor")

    else:
        print("El numero es menor")

    print("Te quedan", intentos, "intentos")

if intentos == 0 and respuesta != num:
    print("Se han acabado los intentos")
    print("El numero era:", num)