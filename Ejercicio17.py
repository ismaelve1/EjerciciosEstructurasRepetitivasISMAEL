#Ejercicio 17
#Una empresa les paga a sus empleados con base en las horas trabajadas en la semana.
#Para esto, se registran los días que trabajó y las horas de cada día. Realice un algoritmo
#para determinar el sueldo semanal de N trabajadores y además calcule cuánto pagó la
#empresa por los N empleados.

trabajadores = int(input("Cuantos trabajadores hay? "))
precio_hora = float(input("Cuanto se paga por hora? "))

total_empresa = 0

for i in range(1, trabajadores + 1):
    dias = int(input("Cuantos dias ha trabajado? "))
    total_horas = 0

    for j in range(1, dias + 1):
        horas = float(input("Horas trabajadas hoy: "))
        total_horas = total_horas + horas

    sueldo = total_horas * precio_hora
    total_empresa = total_empresa + sueldo

    print("Sueldo del trabajador", i, ":", sueldo, "euros")

print("Total pagado por la empresa:", total_empresa, "euros")