# Escreva um programa para controlar uma pequena máquina registradora.
# Voce deve solicitar ao usuário que digite o código do produto e a quantidade comprada.
# Utilize a tabela de códigos a seguir para obter o preço de cada produto
# Seu programa  deve exibir o total das compras depois que o usuário digitar 0.
# Qualquer outro código deve gerar a mensagem de erro "Código inválido".

# codigo| preço
#   1   | 0.50
#   2   | 1.00
#   3   | 4.00
#   5   | 7.00
#   9   | 8.00

total_compras = 0

while True:

    codigo = int(input("Informe o código do produto ou digite 0 para sair e exibir o total das compras: "))

    if codigo == 0:
        print(f"O total das compras foi {total_compras:.2f}")
        break
    elif codigo == 1:
        preco = 0.50
    elif codigo == 2:
        preco = 1.00
    elif codigo == 3:
        preco = 4.00
    elif codigo == 5:
        preco = 7.00
    elif codigo == 9:
        preco = 8.00
    else:
        print("Código invalido")
        continue # utilizada dentro de estruturas de repetição (for e while) para pular a iteração atual
        # e passar para a próxima diretamente, sem executar o restante do código daquela repetição.

    quantidade = int(input("Informe a quantidade comprada: "))
    total = quantidade * preco
    total_compras += total
