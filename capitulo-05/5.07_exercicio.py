# Modifique o exercicio anterior de forma que usuario tambem digite o inicio e o fim da tabuda, em vez de começar com 1 e 10

n = int(input("Tabuada de multiplicação de: "))
inicio = int(input("Digite o inicio da tabuada: "))
fim = int(input("Digite o fim da tabuada: "))
x = inicio
while x <= fim :
    print(f"{n} x {x} = {n*x}")
    x = x + 1