temperatura = float(input("Informe a temperatura atual em °C"))

if temperatura < 15: 
    print("Frio")

if temperatura > 25:
    print("Quente")

elif 15 <= temperatura <= 25:
    print("Agradável")         