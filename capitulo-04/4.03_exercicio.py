# Escreva um programa que leia três números e que imprima o maior e o menor

n1 = float(input("Primeiro numero: "))
n2 = float(input("Segundo numero: "))
n3 = float(input("Terceiro numero: "))

menor = n1
maior = n1

if n2 > maior :
    maior = n2
if n3 > maior :
    maior = n3
if n2 < menor :
    menor = n2
if n3 < menor :
    menor = n3

print(f"O maior numero é {maior} e o menor {menor}")

