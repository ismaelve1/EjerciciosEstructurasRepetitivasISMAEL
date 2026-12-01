#Ejercicio 4
#Realizar un algoritmo que pida números (se pedirá por teclado la cantidad de números a
#introducir). El programa debe informar de cuantos números introducidos son mayores
#que 0, menores que 0 e iguales a 0.

cantidad = int(input("¿Cuantos numeros quieres introducir? "))

positivos = 0
negativos = 0
ceros = 0

for i in range(cantidad):

    numero = int(input("Introduce un numero: "))

    if numero > 0:
        positivos = positivos + 1

    elif numero < 0:
        negativos = negativos + 1

    else:
        ceros = ceros + 1

print("Numeros positivos:", positivos)
print("Numeros negativos:", negativos)
print("Numeros iguales a cero:", ceros)