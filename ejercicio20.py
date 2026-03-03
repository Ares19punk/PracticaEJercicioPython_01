#20. Pide la edad y el estrato de una persona. Si tiene entre 18 y 25 años y su estrato es 1, 2 o 3, 
#muestra "Aplica para el subsidio". Si no cumple alguna de las dos condiciones, muestra "No 
#aplica"

edad = int(input("Digite la edad: "))
estrato = int(input("Digite el estrato: "))

if edad > 17 and edad < 26 and estrato > 0 and estrato < 4:
    print("Aplica para el subsidio")
else:
    print("No aplica para subsidio")
    