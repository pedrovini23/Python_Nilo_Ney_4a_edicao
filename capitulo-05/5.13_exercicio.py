# Escreva um programa que pergunte o valor inicial de uma divida e o juro mensal.
# Pergunte tambem o valor mensal que será pago.
# Imprima o numero de meses para que a divida seja paga, o total pago e o total de juros pago

divida = float(input("Insira o valor inicial da divida: "))
juros_mensal = float(input("Insira o valor do juro mensal: "))
valor_mensal_pago = float(input("Insira o valor mensal pago: "))
mes = 1

if divida *(juros_mensal/100) >= valor_mensal_pago:
    print("Impossivel pagar")
else:
    saldo = divida
    juros_pago = 0
    while saldo > valor_mensal_pago:
        juros = saldo * juros_mensal / 100
        saldo = saldo + juros - valor_mensal_pago
        juros_pago = juros_pago + juros
        print(f"O saldo do mes {mes} é de {saldo:.2f}")
        mes = mes + 1
    print(f"Para pagar a divida de {divida:.2f}, {juros_mensal}% de juros")
    print(f"Você precisará de {mes - 1} meses, pagando um total de {juros_pago:.2f} de juros")
    print(f"No ultimo mes voce teria um saldo de {saldo:.2f}")
