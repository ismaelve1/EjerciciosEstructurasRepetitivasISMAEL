#Ejercicio 7
#Realizar un algoritmo que muestre la tabla de multiplicar de un número introducido por
#teclado.

numero = int(input("Introduce un numero: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)