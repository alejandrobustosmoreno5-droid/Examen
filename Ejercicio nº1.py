#Escribe un programa que pida los kilómetros recorridos, los litros consumidos y el precio del litro de combustible, y muestre, con dos decimales:
#Primero pregunta los kilometros que has recorrido los litros y el precio del litro
kilometros = float(input("Kilómetros recorridos: "))
litros = float(input("Litros consumidos: "))
precio = float(input("Precio del litro (€): "))

#Aqui lo que hacemos es la cuenta para saber cuanto consume de litros cada 100km
consumo = (litros / kilometros) * 100
coste = litros * precio

#Aqui calcula el coste del viaje gracias a que ya tenemos los litro en 100km pues con el precio de la gasolina se calcula el viaje
print("Consumo:", format(consumo, ".2f"), "litros cada 100 km")
print("Coste del viaje:", format(coste, ".2f"), "€")
