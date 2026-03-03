sueldo = float(input("Ingrese su salario mensual: "))
print("")

if sueldo < 1500000:
    print("No paga impuesto")

elif sueldo > 1500000 and sueldo < 3000000:
    valor_pagar = sueldo * 0.05
    print("Impuesto a pagar (5%) :",valor_pagar)

else:
    valor_pagar = sueldo * 0.1
    print("Impuesto a pagar (10%) :",valor_pagar)
