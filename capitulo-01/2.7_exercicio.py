peso_Testes = 0.2 # 20
peso_Trabalho = 0.3 # 30
peso_Prova = 0.5 # 50

nota_Testes = 6
nota_Trabalhos = 8
nota_Prova = 7

divisor = peso_Testes + peso_Trabalho + peso_Prova

media_ponderada = ((peso_Testes * nota_Testes) + (peso_Trabalho * nota_Trabalhos) + (peso_Prova * nota_Prova)) / divisor

print(f"A média ponderada é : {media_ponderada:.2f}")

# A média ponderada é : 7.10