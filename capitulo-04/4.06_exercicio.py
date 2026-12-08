# Escreva um programa que pergunte a distância que um passageiro deseja percorrer em km.
# Calcule o preço da passagem, cobrando R$ 0,50 por km para viagens de até 200 km, e R$ 0,45 para viagens mais longas

Km = int(input("Digite a quantidade de km: "))

if Km <= 200:
    passagem = Km * 0.50
else :
    passagem = Km * 0.45
print(F"A passagem ficou R${passagem:.2f}")