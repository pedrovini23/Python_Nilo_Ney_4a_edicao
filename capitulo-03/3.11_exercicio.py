# Faça um programa que solicite o preço de uma mercadoria e o percentual de desconto.
# Exiba o valor do desconto e o preço a pagar

mercadoria = float(input("Digite o valor do mercadoria: "))
desconto = float(input("Digite o valor do desconto %: "))

valor_descontado = mercadoria * (desconto / 100)
novo_valor = mercadoria - valor_descontado

print(f"A mercadoria sofreu um desconto de {valor_descontado:.2f} e o novo preço é {novo_valor:.2f} ")