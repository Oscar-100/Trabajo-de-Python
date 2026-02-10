
nombre = input("Ingrese el nombre del estudiante: ")
programa = input("Ingrese el programa de formación: ")
ficha = input("Ingrese la ficha: ")

nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))
nota4 = float(input("Ingrese la nota 4: "))
nota5 = float(input("Ingrese la nota 5: "))

promedio = (nota1 + nota2 + nota3 + nota4 + nota5) / 5

print("Nombre:", nombre)
print("Programa:", programa)
print("Promedio final:", promedio)