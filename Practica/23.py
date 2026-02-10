
altura_montaña = 7   
tiempo_montaña = 5      

velocidad = altura_montaña / tiempo_montaña

h = float(input("Ingrese la altura que desea subir en metros: "))

t = h / velocidad

print("El tiempo estimado para subir", h, "metros es:", round(t, 2), "horas")