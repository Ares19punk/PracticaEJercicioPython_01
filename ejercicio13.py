#Pide el precio de un producto. Si cuesta más de $100.000, aplica un descuento del 10% y 
#muestra el precio final. Si no, muestra el precio sin cambios.

precio = int(input("Digite el precio del producto: "))
descuento = 0
if precio > 100000:
    descuento = precio *0.1
    total = precio - descuento
    print("Aplcia descuento")
else:
    print("No aplica descuento")

    total = precio - descuento

print("Valor a pagar: ",total)