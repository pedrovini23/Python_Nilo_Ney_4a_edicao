# Escreva um programa que leia 2 numeros e que pergunte qual operação voce deseja realizar.
# Voce deve poder calcular soma (+), subtralção (-), multiplicação (*) e divisão (/).
# Exiba o resultado da operação solicitada

a = float(input("Digite o primeiro numero: "))
b = float(input("Digite o segundo numero: "))
print("- (+) - (-) - (*) - (/)")
operacao = input("Insira o sinal da operacao que deseja realizar: ")

if operacao == "+":
    print(f"{a + b:.2f}")
elif operacao == "-":
    print(f"{a - b:.2f}")
elif operacao == "*":
    print(f"{a * b:.2f}")
elif operacao == "/":
    print(f"{a / b:.2f}")
else:
    print("Operacao invalida")