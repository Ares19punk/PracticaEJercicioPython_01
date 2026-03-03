#Pide dos números y muestra cuál es el mayor. Si son iguales, indícalo también.

numero1 = int(input("DIgite numero 1: "))
numero2 = int(input("DIgite numero 2: "))

if numero1 < numero2:
    print("Numero mayor: ",numero2)
elif numero1 == numero2:
    print("Los numeros son iguales")
else:
    print("Numero mayor: ",numero1)