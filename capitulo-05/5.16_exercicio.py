# Execute os seguintes valores: 501, 745,384,2,7 e 1
# Programa 5.1: contagem de cédula página 146

valor = int(input("Digite o valor a pagar: "))
cedulas = 0
atual = 50
a_pagar = valor
while True:
    if atual <= a_pagar:
        a_pagar -= atual
        cedulas += 1
    else:
        print(f"{cedulas} cedula(s) de R${atual}")
        if a_pagar == 0:
            break
        if atual == 50:
            atual = 20
        elif atual == 20:
            atual = 10
        elif atual == 10:
            atual = 5
        elif atual == 5:
            atual = 1
        cedulas = 0

#  Digite o valor a pagar: 384
# 7 cedula(s) de R$50
# 1 cedula(s) de R$20
# 1 cedula(s) de R$10
# 0 cedula(s) de R$5
# 4 cedula(s) de R$1