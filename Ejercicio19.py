#Ejercicio 19
#Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta que
#seleccionamos la opción de “Salir”.

opcion = 0

while opcion != 3:

    print("----- MENU -----")
    print("1. Saludar")
    print("2. Mostrar un mensaje")
    print("3. Salir")

    opcion = int(input("Elige una opcion: "))

    if opcion == 1:
        print("Hola!")

    elif opcion == 2:
        print("Bienvenido al programa")

    elif opcion == 3:
        print("Saliendo del programa...")

    else:
        print("Opcion no valida")