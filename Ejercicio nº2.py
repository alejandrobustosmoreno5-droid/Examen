importe = float(input("Importe de la compra: "))
premium = input("¿Es premium? (S/N): ")

if importe < 0 or (premium != "S" and premium != "N"):
    print("Error")

else:
    envio = 4.95

    if premium == "S" or importe >= 50:
        envio = 0

    total = importe + envio

    print("Gastos de envío:", envio)
    print("Total a pagar:", round(total, 2))