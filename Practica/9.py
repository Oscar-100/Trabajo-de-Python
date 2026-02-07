sueldo_base = float(input("Sueldo: "))

venta1 = float(input("Valor de la primera venta: "))
venta2 = float(input("Valor de la segunda venta: "))
venta3 = float(input("Valor de la tercera venta: "))

comision_total = venta1 + venta2 + venta3 * 0.10
total_mes = sueldo_base + comision_total

print("Sueldo base:", sueldo_base)
print("Comisión total:", comision_total)
print("Total recibido en el mes:", total_mes)