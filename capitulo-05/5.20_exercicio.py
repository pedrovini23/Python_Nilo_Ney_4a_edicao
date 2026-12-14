# O que acontece se digitarmos 0,001 no programa anterior ? Caso ele não funcione, altere-o de forma a corrigir o problema.

# Digite o valor a pagar: 0.001
# 0 cedula(s) de R$100.00


valor = float(input("Digite o valor a pagar: "))

if valor * 100 != int(valor * 100):
    print("Valor inválido")
else:
    cedulas = 0
    atual = 100
    a_pagar = valor
    while True:

        if atual <= a_pagar:
            a_pagar -= atual
            cedulas += 1
        else:
            if atual >= 1:
                print(f"{cedulas} cedula(s) de R${atual:.2f}")
            else:
                print(f"{cedulas} moeda(s) de R${atual:.2f}")

            if a_pagar < 0.01:
                break
            elif atual == 100:
                atual = 50
            elif atual == 50:
                atual = 20
            elif atual == 20:
                atual = 10
            elif atual == 10:
                atual = 5
            elif atual == 5:
                atual = 1
            elif atual == 1:
                atual = 0.50
            elif atual == 0.50:
                atual = 0.10
            elif atual == 0.10:
                atual = 0.05
            elif atual == 0.05:
                atual = 0.01
            elif atual == 0.02:
                atual = 0.01
            cedulas = 0

