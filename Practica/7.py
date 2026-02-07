
horas= int(input("Ingrese las horas: "))
minutos=int(input("Ingrese los minutos: "))
segundos=int(input("Ingrese los segundos: "))

segundos_totales = horas * 3600 + minutos * 60 + segundos

print(f"El tiempo equivale a {segundos_totales} segundos.")