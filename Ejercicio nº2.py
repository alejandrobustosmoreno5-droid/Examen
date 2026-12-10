#Una tienda en línea cobra 4,95 € de gastos de envío, salvo en dos casos en los que el envío es gratis: si el cliente es
# premium o si la compra es de 50 € o más. Escribe un programa que pida el importe de la compra y si el cliente es
# premium (S/N), y muestre los gastos de envío y el total a pagar.
#Primero pregunta el importe de la compra y si eres premium o no para ver si le sale gratis el envio o no

importe = float(input("Importe de la compra: "))
premium = input("¿Es premium? (S/N): ")

#Aqui coge el importe de la compra y si es premium o no y dependiendo el resultado te pone para que tengas que pagar envio o no
if importe <0 or (premium != "S" and premium != "N"):

    envio = 4.95

    if premium == "S" or importe >= 50:
        envio = 0

#Aqui suma el importe y el envio
    total = importe + envio

#Y aqui te muestra en pantalla los gastos de envio y el total de la compra
    print("Gastos de envío:", envio)
    print("Total a pagar:", round(total, 2))