# Escreva um programa que pergunte o salário do funcionário e calcule o valor do aumento.
# Para salários superiores a R$ 1.250, calcule um aumento de 10%. Para os inferiores ou iguais, de 15%

salario = float(input("Digite o salario: "))

if salario > 1250:
    aumento = salario * 0.10
if salario <= 1250:
    aumento = salario * 0.15
novo_salario = salario + aumento
print(f"Novo salario: {novo_salario:.2f} aumento: {aumento:.2f}")