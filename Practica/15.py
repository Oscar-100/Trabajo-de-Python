
monto_venta = float(input("Ingrese el monto de la venta: "))

iva = monto_venta * 0.19
total_pagar = monto_venta + iva

print("IVA (19%):", iva)
print("Total a pagar:", total_pagar)


pago_cliente = float(input("Ingrese la cantidad con la que paga el cliente: "))

cambio = pago_cliente - total_pagar

print("Cambio:", cambio)