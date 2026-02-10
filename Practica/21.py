
nombre = input("Ingrese el nombre del aprendiz: ")
direccion = input("Ingrese la dirección: ")
anio_nacimiento = int(input("Ingrese el año de nacimiento: "))

anio_actual = 2026
edad = anio_actual - anio_nacimiento

print("\n--- Información del aprendiz ---")
print("Nombre:", nombre)
print("Dirección:", direccion)
print("Año de nacimiento:", anio_nacimiento)
print("Edad:", edad, "años")