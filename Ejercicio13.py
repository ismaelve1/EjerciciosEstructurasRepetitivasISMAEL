#Ejercicio 13
#Una empresa tiene el registro de las horas que trabaja diariamente un empleado durante
#la semana (seis días) y requiere determinar el total de éstas, así como el sueldo que
#recibirá por las horas trabajadas.

total_horas = 0

sueldo_hora = float(input("Introduce el sueldo por hora: "))

for i in range(1, 7):
    horas = float(input("Introduce las horas trabajadas: "))
    total_horas = total_horas + horas

sueldo = total_horas * sueldo_hora

print("Total de horas trabajadas:", total_horas)
print("Sueldo total:", sueldo, "euros")