#Ejercicio 11
#Escribe un programa que diga si un número introducido por teclado es o no primo. Un
#número primo es aquel que sólo es divisible entre él mismo y la unidad. Nota: Es
#suficiente probar hasta la raíz cuadrada del número para ver si es divisible por algún
#otro número.

numero = int(input("Introduce un numero: "))

primo = True

if numero <= 1:
    primo = False

else:
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break

if primo:
    print("Es primo")
else:
    print("No es primo")