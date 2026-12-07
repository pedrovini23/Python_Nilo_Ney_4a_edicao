# Faça um programa que calcule o tempo de uma viagem de carro.
# Pergunte a distância a percorrer e a velocidade média esperada para viagem

distancia = float(input("Distancia a ser percorrida em km :"))

velocidade = float(input("Velocidade média em km/h: "))

tempo = distancia / velocidade

hora = tempo // 1
minutos = (tempo*60) % 60
segundos = (minutos%1) * 60

print(f"Uma viagem de {distancia:.0f}KM, percorrida a uma velocidade média de {velocidade:.0f} km/h, levará {hora:.0f} horas {minutos:.0f} minutos {segundos:.0f} segundos.")

