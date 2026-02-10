
precio = float(input("Precio unitario: "))
cantidad = int(input("Cantidad: "))
descuento = float(input("Descuento (%): "))

subtotal = precio * cantidad

subtotal_desc = subtotal - (subtotal * descuento / 100)

iva = subtotal_desc * 0.19

precio_neto = subtotal_desc + iva

print("Subtotal:", subtotal)
print("Subtotal con descuento:", subtotal_desc)
print("IVA:", iva)
print("Precio neto:", precio_neto)