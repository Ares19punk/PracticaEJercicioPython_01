# Pide las 3 notas de un estudiante, calcula el promedio y di si aprobó, reprobó o va a 
# habilitación (entre 55 y 59).

print("Por favor ingrese las notas del estudainte: ")
print("")
nota1 = float(input("Ingrese la nota 1: "))
print("")
nota2 = float(input("Ingrese la nota 2: "))
print("")
nota3 = float(input("Ingrese la nota 3: "))
print("")

promedio = (nota1+nota2+nota3)/3

if promedio < 55:
    print("Estado: reprobó")

elif promedio > 59:
    print("Estado: Aprobó")

else:
    print("Estado: Habilitación")