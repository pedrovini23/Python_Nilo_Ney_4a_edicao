# Escreva um programa que calcule o preço a pagar pelo fornecimento de energia elétrica.
# Pergunte a quantidade de kWh consumida e o tipo de instalação: R para residências, I para indústrias e C para comercios

# |   Preço por tipo e faixa de consumo   |
# | Tipo        | Faixa (kWh)   | Preço   |
# | Residencial | Até 500       | R$ 0,40 |
# |             | Acima de 500  | R$ 0,65 |
# | Comercial   | Até 1000      | R$ 0,55 |
# |             | Acima de 1000 | R$ 0,60 |
# | Industrial  | Até 5000      | R$ 0,55 |
# |             | Acima de 5000 | R$ 0,60 |

print("Tipos de instalação Residencial, Industrial, Comercial")
Tipo_instalacao = input("Qual o tipo de instalacao 'R' 'I' 'C': ")
kWh_consumido = int(input("Digite a quantidade de kWh consumido: "))

if Tipo_instalacao == 'R':
    if kWh_consumido <= 500:
        kWh = kWh_consumido * 0.40
    else:
        kWh = kWh_consumido * 0.65
elif Tipo_instalacao == 'I':
    if kWh_consumido <= 5000:
        kWh = kWh_consumido * 0.55
    else:
        kWh = kWh_consumido * 0.60
elif Tipo_instalacao == 'C':
    if kWh_consumido <= 1000:
        kWh = kWh_consumido * 0.55
    else:
        kWh = kWh_consumido * 0.60
else:
    print("Tipo de instalacao incorreta")
print(f"O preço a pagar é R${kWh:.2f}")