# Escreva um programa que pergunte o depósito inicial e a taxa de juros de uma poupança. Exiba os valores
# mês a mês para os 24 primeiros meses. Escreva o total ganho com juros no período.

deposito = float(input("Digite o valor do deposito: "))
juros = float(input("Digite a taxa de juros: "))
mes = 1
deposito_inicial = deposito
while mes <= 24:
    rendimento = deposito * (juros / 100)
    deposito = deposito + rendimento
    print(f"No mês {mes} o saldo será de R$ {deposito:.2f}")
    mes = mes + 1
print(f"O saldo total com juros será de {deposito-deposito_inicial:.2f}") # saldo total ta saindo zero")

