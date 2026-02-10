salario = float(input("Ingrese el salario del empleado: "))
ahorro = float(input("Ingrese el valor de ahorro mensual programado: "))

salud = salario * 0.125
pension = salario * 0.16
total_deducciones = salud + pension + ahorro
total_recibir = salario - total_deducciones


print("\n--- COLILLA DE PAGO ---")
print("Salario del empleado:", salario)
print("Ahorro mensual programado:", ahorro)
print("Deducción por salud (12.5%):", salud)
print("Deducción por pensión (16%):", pension)
print("Total a recibir:", total_recibir)