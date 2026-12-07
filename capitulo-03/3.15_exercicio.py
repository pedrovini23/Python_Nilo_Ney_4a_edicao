# Escreva um programa para calcular a redução do tempo de vida de um fumante.
# Pergunte a quantidade de cigarros fumados por dia e a quantidade de anos ele já fumou.
# Considere que um fumante perde 10 min de vida a cada cigarro, e calcule quantos dias de vida um fumante perderá.
# Exiba o tatal em dias.

cigarro_por_dia = int(input("Digite a quantidade de cigarros fumados por dia: "))
anos_fumados = int(input("Digite a quantidade de anos fumados: "))

ano = 365
vida_perdida = 10

cigarros_total = cigarro_por_dia * (ano * anos_fumados)

minutos_perdidos = cigarros_total * vida_perdida

dias_perdidos = minutos_perdidos / 1440 # 24h tem 1440 min

print(f"Um fumante que fuma {cigarro_por_dia} cigarros por dia, em {anos_fumados} anos perderá {dias_perdidos:.2f} dias de vida")