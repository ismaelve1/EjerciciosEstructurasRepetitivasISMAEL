#Ejercicio 3
#Algoritmo que pida números hasta que se introduzca un cero. Debe imprimir la suma y
#la media de todos los números introducidos.

suma = 0
contador = 0

numero = int(input("Introduce un numero: "))

while numero != 0:
    suma = suma + numero
    contador = contador + 1

    numero = int(input("Introduce otro numero: "))

if contador > 0:
    media = suma / contador
    print("La suma es:", suma)
    print("La media es:", media)
else:
    print("No has introducido ningun numero")