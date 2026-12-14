# Referencia ao livro pag 141,142 5.2 Acumuladores

n=1
soma = 0
while n <= 10:
    x = int(input(f"Digite o {n} número: "))
    soma = soma + x
    n = n + 1
print(f"Soma: {soma}")

x = 1
soma = 0
while x <= 5:
    n = int(input(f"{x} Digite o número: "))
    soma = soma + n
    x = x + 1
print(f"Média: {soma/5}")