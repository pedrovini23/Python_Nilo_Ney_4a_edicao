# Escreva um programa que verifique se um número é palíndromo. Um número é palíndromo se continua o
# mesmo caso seus dígitos sejam invertidos. Exemplos: 454, 10501

numero = int(input("Digite um número: "))

original = numero
invertido = 0

while numero > 0:
    digito = numero % 10
    invertido = invertido * 10 + digito
    numero = numero // 10

if original == invertido:
    print(f"{original} é palíndromo")
else:
    print(f"{original} não é palíndromo")
