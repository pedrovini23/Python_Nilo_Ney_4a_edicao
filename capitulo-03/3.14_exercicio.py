# Escreva um programa que pergunte a velocidade em km percorridos por um carro alugado pelo usuário,
# assim como a quantidade de dias pelos quais o carro foi alugado. Calcule o preço a pagar,
# sabendo que o carro custa R$ 60 por dia e R$ 0,15 por km rodado

aluguel_dia = 60
km_rodado = 0.15

km_percorrido = float(input("Quantos Km percorrido: "))
qtd_dias = int(input("Informe a quantidade de dias alugado: "))

preco_final = (aluguel_dia * qtd_dias) + (km_rodado * km_percorrido)

print(f"O preço a pagar é R$ {preco_final:.2f}")