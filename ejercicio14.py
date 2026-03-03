#Pide la temperatura actual e indica si hace frío (menos de 15°), calor (más de 28°) o está 
#agradable.

tem = float(input("Ingrese la temperatura: "))

if tem < 15:
    print("Clima frio")
elif tem > 28:
    print("Clima calido")

else:
    print("Clima agradable")