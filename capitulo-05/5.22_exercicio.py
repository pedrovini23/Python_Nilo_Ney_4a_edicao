# Escreva um programa que exiba uma lista de opções (menu): adição, subtração, divisão, multiplicação e sair. ]
# Imprima a tabuada da operação escolhida. Repita até que a opção de saída escolhida seja escolhida.

while True:
    opcao = input("Digite a opcao: (+)adição, (-)subtração, (/)divisão, (*)multiplicação e (0)sair: ")
    if opcao == "0":
        break
    contador = 1
    valor = int(input("Digite um numero inteiro: "))
    if opcao == "+":
        j = int(input("Digite até numero que será adicionado: "))
        while contador <= j:
            b = (valor + contador)
            print(f"{valor} + {contador} = {b}")
            contador += 1
    elif opcao == "-":
        j = int(input("Digite Até que numero será subtraido: "))
        while contador <= j:
            b = (valor - contador)
            print(f"{valor} - {contador} = {b}")
            contador += 1
    elif opcao == "/":
        j = int(input("Digite Até que numero será dividido: "))
        while contador <= j:
            b = (valor / contador)
            print(f"{valor} / {contador} = {b}")
            contador += 1
    elif opcao == "*":
        j = int(input("Digite Até que numero será multiplicado: "))
        while contador <= j:
            b = (valor * contador)
            print(f"{valor} X {contador} = {b}")
            contador += 1
