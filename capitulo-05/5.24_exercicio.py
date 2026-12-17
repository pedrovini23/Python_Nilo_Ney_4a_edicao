# Modifique o programa anterior de forma a ler um numero n.
# Imprima os n primeiros numero primos

numero = 1
divisor = 1
qtd_divisoes = 0
ciclo = 0
limite = int(input("Digite para saber o(s) N numero(s) primo(s): Digite N: " ))

while ciclo < limite:

    if divisor <= numero:

        if numero % divisor == 0:
            qtd_divisoes += 1

        divisor += 1

    else:

        if qtd_divisoes == 2:
            print(numero,end=" ")
            ciclo += 1

        numero += 1
        divisor = 1
        qtd_divisoes = 0