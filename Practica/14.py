
articulo1 = input("Nombre del artículo 1: ")
precio1 = float(input("Precio del artículo 1: "))
cantidad1 = int(input("Cantidad del artículo 1: "))

articulo2 = input("Nombre del artículo 2: ")
precio2 = float(input("Precio del artículo 2: "))
cantidad2 = int(input("Cantidad del artículo 2: "))

articulo3 = input("Nombre del artículo 3: ")
precio3 = float(input("Precio del artículo 3: "))
cantidad3 = int(input("Cantidad del artículo 3: "))

articulo4 = input("Nombre del artículo 4: ")
precio4 = float(input("Precio del artículo 4: "))
cantidad4 = int(input("Cantidad del artículo 4: "))

total1 = precio1 * cantidad1
total2 = precio2 * cantidad2
total3 = precio3 * cantidad3
total4 = precio4 * cantidad4

subtotal = total1 + total2 + total3 + total4
iva = subtotal * 0.19
total_factura = subtotal + iva

# Salida
print("\n--- FACTURA ---")
print(articulo1, "Cantidad:", cantidad1, "Total:", total1)
print(articulo2, "Cantidad:", cantidad2, "Total:", total2)
print(articulo3, "Cantidad:", cantidad3, "Total:", total3)
print(articulo4, "Cantidad:", cantidad4, "Total:", total4)

print("Subtotal:", subtotal)
print("IVA (19%):", iva)
print("Total a pagar:", total_factura)