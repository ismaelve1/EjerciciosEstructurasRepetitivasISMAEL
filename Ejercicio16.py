#Ejercicio 16
#Una empresa les paga a sus empleados con base en las horas trabajadas en la semana.
#Realice un algoritmo para determinar el sueldo semanal de N trabajadores y, además,
#calcule cuánto pagó la empresa por los N empleados.

trabajadores = int(input("Cuantos trabajadores hay? "))
precio_hora = float(input("Cuanto se paga por hora? "))

total_empresa = 0

for i in range(1, trabajadores + 1):
    horas = float(input("Introduce las horas trabajadas: "))

    sueldo = horas * precio_hora
    total_empresa = total_empresa + sueldo

    print("Sueldo del trabajador", i, ":", sueldo, "euros")

print("Total pagado por la empresa:", total_empresa, "euros")