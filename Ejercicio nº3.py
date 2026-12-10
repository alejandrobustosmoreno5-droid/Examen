#Escribe un programa que pida una contraseña hasta que sea correcta (la contraseña es python2026), con un máximo de 3 intentos:
#Pide la contraseña
intentos = 0
contraseña = ""

#Dice que tienes 3 intentos y que la cntraseña es "python2026"
while intentos < 3 and contraseña != "python2026":

#Si pones mal la contraseña te quita un intento
    contraseña = input("Contraseña: ")
    intentos = intentos + 1

    if contraseña != "python2026":
        print("Contraseña incorrecta. Te quedan", 3 - intentos, "intentos")

if contraseña == "python2026":
#Si la contraseña esta bien puesta  te muestra acceso concedido si no te muestra cuenta bloqueada al terminar los 3 intentos
    print("Acceso concedido en", intentos, "intentos")
else:
    print("Cuenta bloqueada")