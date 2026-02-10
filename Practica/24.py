
P = float(input("Ingrese el monto del préstamo: "))

tasa = 0.05   
plazo = 5   

interes_anual = P * tasa * 1

interes_trimestre = P * tasa * 0.25

interes_mes = P * tasa * (1/12)

interes_total = P * tasa * plazo

total_pagar = P + interes_total

print("Interés en un año:", round(interes_anual, 2))
print("Interés en el tercer trimestre:", round(interes_trimestre, 2))
print("Interés en el primer mes:", round(interes_mes, 2))
print("Total a pagar en 5 años (capital + intereses):", round(total_pagar, 2))