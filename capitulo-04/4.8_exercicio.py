# Calcule a conta da operadora Tchau usando else

print("Planos da operadora Tchau: falopouco e falomuito")
plano = input("Informe o nome do plano: ")
if plano != "falopouco" and plano != "falomuito":
    print("Não conheço este plano plano")
elif plano == "falopouco":
    minutos_no_plano = 100
    extra = 0.20
    preco = 50
    minutos_consumidos = int(input("Quantos minutos voce consumiu: "))

    if minutos_consumidos > minutos_no_plano:
        suplemento = extra * (minutos_consumidos - minutos_no_plano)
    else:
        suplemento = 0

    print(f"{preco + suplemento:.2f}")
else:
    minutos_no_plano = 500
    extra = 0.15
    preco = 99
    minutos_consumidos = int(input("Quantos minutos voce consumiu: "))

    if minutos_consumidos > minutos_no_plano:
        suplemento = extra * (minutos_consumidos - minutos_no_plano)
    else:
        suplemento = 0

    print(f"{preco + suplemento:.2f}")

