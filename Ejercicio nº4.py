#Escribe un programa que pida la temperatura de cada uno de los 7 días de la semana y muestre
#Primeroe preguntaremos la temperatura de cada dia para poder hacer la media la maxima los dias bajo cero y poner si es una semana fria o calurosa

suma = 0
maxima = -100
dia = 0
bajo = 0

for i in range(1, 8):

    temp = float(input("Temperatura del día: "))
    suma = suma + temp

    if temp > maxima:
        maxima = temp
        dia = i

    if temp < 0:
        bajo = bajo + 1

media = suma / 7
#Hacemos la los calculos de la temperatura media de la maxima y de dias
print("Temperatura media:", round(media, 2))
print("Temperatura máxima:", maxima)
print("Día:", dia)
print("Días bajo cero:", bajo)

if media < 10:
    print("Semana fría")
elif media < 25:
    print("Semana templada")
else:
    print("Semana calurosa")
