# Pide una nota de 0 a 100 y di si el estudiante aprobó (≥60) o reprobó.

nota = int(input("Digite la nota definitiva: "))

if nota < 60:
    print("Reprobo")

else:
    print("Aprobo")