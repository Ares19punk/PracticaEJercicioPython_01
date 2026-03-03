#18. Pide el ancho y el largo de un cuarto en metros. Calcula el área y di si es pequeño (menos de 
#12m²), mediano (entre 12 y 20m²) o grande (más de 20m²).

ancho = int(input("Digite el ancho del cuarto: "))
largo = int(input("DIgite el largo del cuarto: "))

area = ancho * largo

if area < 12:
    print("El cuarto es pequeño")
elif area > 20:
    print("El cuarto es grande")
else:
    print("El cuarto es mediano")

    