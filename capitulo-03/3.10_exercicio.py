# Faça um programa que calcule o aumento de um salário, Ele deve solicitar o valor do salário e a porcentagem do aumento.
# Exiba o valor do aumento e do novo salario

salario = float(input("Informe o salario: "))
porcentagem = float(input("Informe o aumento em porcentagem %: "))

aumento = salario * (porcentagem / 100)
novo_salario = salario + aumento

print(f"O salario sofreu um aumento de R${aumento:.2f} passando a ser R${novo_salario:.2f} ")