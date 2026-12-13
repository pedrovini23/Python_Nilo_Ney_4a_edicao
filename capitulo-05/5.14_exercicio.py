# Escreva um programa que leia numeros inteiros do teclado.
# O programa deve ler os numeros até que o usuario digite 0(zero).
# No final da execução, exiba a quantidade de números digitados, assim como a soma e a média aritmética

n = 0 #  quantidade numeros digitados
s = 0 # variavel auxiliar para somar os numeros digitados
while True:
    v = int(input("Digite um valor a somar ou 0 para sair: "))
    if v == 0:
        break
    s += v # soma dos numeros digitados
    n = n + 1 # quantidade de numeros digitados

if n > 0:
    media = s / n
else:
    media = 0
print(f"A quantidade de numeros digitados foi {n}")
print(f"A soma dos numeros digitados foi {s}")
print(f"A media dos numeros digitados foi {media:.1f}")
