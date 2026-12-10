intentos = 0
contraseña = ""

while intentos < 3 and contraseña != "python2026":

    contraseña = input("Contraseña: ")
    intentos = intentos + 1

    if contraseña != "python2026":
        print("Contraseña incorrecta. Te quedan", 3 - intentos, "intentos")

if contraseña == "python2026":
    print("Acceso concedido en", intentos, "intentos")
else:
    print("Cuenta bloqueada")