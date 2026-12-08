# Escreva um programa para aprovar o empréstimo bancário para compra de uma casa.
# O programa deve perguntar o valor da casa a comprar, o salario e a quantidade de anos a pagar.
# O valor da prestação mensal não pode ser superior a 30% do salario.
# Calcule o valor da prestacao como sendo o valor da casa a comprar dividido pelo numero de meses a pagar

valor_casa = float(input("Digite o valor da casa a comprar: "))
salario = float(input("Digite o salario: "))
anos_a_pagar = int(input("Anos a pagar: "))
meses = anos_a_pagar * 12
prestacao = valor_casa / meses

if prestacao > salario * 0.3:
    print("Não pode obter o empréstimo")
else:
    print(f"Valor da prestação: R$ {prestacao:.2f} empréstimo aprovado")