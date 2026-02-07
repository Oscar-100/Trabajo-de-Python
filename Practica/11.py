# Calcular la nota final de Algoritmos

parcial1 = float(input(" primer parcial: "))
parcial2 = float(input(" segundo parcial: "))
parcial3 = float(input(" tercer parcial: "))
examen_final = float(input(" examen final: "))
trabajo_final = float(input(" trabajo final: "))

promedio_parciales = parcial1 + parcial2 + parcial3 / 3
nota_final = promedio_parciales * 0.55 + examen_final * 0.30 + trabajo_final * 0.15 

print("Promedio de parciales:", promedio_parciales)
print("Nota final de Algoritmos:", nota_final)