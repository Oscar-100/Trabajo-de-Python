
valor_compra = float(input("Ingrese el valor de la compra: "))

valor_con_descuento = valor_compra * 0.90
iva = valor_con_descuento * 0.19
total_factura = valor_con_descuento + iva

print(f"Valor de la compra: ${valor_compra:,.2f}")
print(f"Valor con descuento (10%): ${valor_con_descuento:,.2f}")
print(f"IVA (19%): ${iva:,.2f}")
print(f"Total de la factura: ${total_factura:,.2f}")