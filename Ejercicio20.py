#Ejercicio 20
#Mostrar en pantalla los N primero número primos. Se pide por teclado la cantidad de
#números primos que queremos mostrar

cantidad = int(input("Cuantos numeros primos quieres mostrar? "))

numero = 2
contador = 0

while contador < cantidad:
    primo = True

    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print(numero)
        contador = contador + 1

    numero = numero + 1