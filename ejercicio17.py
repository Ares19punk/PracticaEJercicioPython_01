#17. Pide el número de kilómetros recorridos por un taxi y el tiempo en minutos. Si el viaje dura 
#menos de 10 minutos cobra $5.000, si no cobra $800 por kilómetro. Muestra el valor a pagar

km = float(input("Digite los kilometros recorridos: "))
tiempo = float(input("DIgite el tiempo recorrido: "))

if tiempo < 10:
    tarifa = 5000
    print("Valor a pagar (tarifa minima): ",tarifa)
else:
    tarifa = km * 800
    print("Valor a pagar por kilometro: ",tarifa)







