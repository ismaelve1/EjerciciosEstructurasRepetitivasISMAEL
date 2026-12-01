numero1 = int(input("Introduce el primer numero: "))
numero2 = int(input("Introduce el segundo numero: "))

for i in range(numero1, numero2 + 1):
    if i % 2 == 0:
        print(i)