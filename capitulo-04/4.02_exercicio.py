# Escreva um programa que pergunte a velocidade do carro de um usuário.
# Caso ultrapasse 80 km/h, exiba uma mensagem dizendo que o usuário foi multado.
# Nesse caso, exiba o valor da multa, cobrando R$ 5 por km acima de 80 km/h

km_h = int(input("Digite a velocidade do carro em km/h: "))
multa_km = km_h % 80
multa_total = float(multa_km * 5)

if km_h > 80:
    print(f"você foi multado em R${multa_total:.2f}")
