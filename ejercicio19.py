#9. Pide el usuario y la contraseña. Si el usuario es "admin" y la contraseña es "1234", muestra 
#"Acceso concedido". En cualquier otro caso, "Acceso denegado".

usuario = "admin"
contraseña = "1234"

login = input("Ingrese usuario: ")
pasword = input("Ingrese contraseña: ")

if login == usuario and contraseña == pasword:
    print("Acceso concedido")
else:
    print("Acceso denegado")

    