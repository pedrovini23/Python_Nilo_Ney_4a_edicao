# Altere o exercicio anterior de forma a perguntar tambem o valor depositado mensalmente.
# Esse valor será depositado no inicio de cada mes, e voce deve consedera-lo para o calculo de juros do mes seguinte


deposito_inicial = float(input("Digite o valor do deposito inicial: "))
juros = float(input("Digite o valor do juros: "))
deposito_mensal = float(input("Digite o valor do deposito mensal: "))
mes = 1
saldo = deposito_inicial

while mes <= 24:
    saldo = saldo + (saldo * (juros/100)) + deposito_mensal
    print(f"saldo do mes {mes} é de {saldo:.2f}")
    mes = mes + 1
print(f"o ganho obtido foi de {saldo-deposito_inicial:.2f}")