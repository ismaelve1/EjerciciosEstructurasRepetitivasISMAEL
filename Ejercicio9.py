#Ejercicio 9
#Escribe un programa que dados dos números, uno real (base) y un entero positivo
#(exponente), saque por pantalla el resultado de la potencia. No se puede utilizar el
#operador de potencia.

base = float(input("Introduce la base: "))
exponente = int(input("Introduce el exponente: "))

resultado = 1

for i in range(exponente):
    resultado = resultado * base

print("El resultado es:", resultado)