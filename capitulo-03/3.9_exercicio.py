# Escreva um programa que leia a quantidade de dias, horas, minutos e segundos. calcule o total em segundos
print("Informe a quatidade a converter em segundos")
dias = int(input("Dias: "))
horas = int(input("Horas: "))
minutos = int(input("Minutos: "))
segundos = int(input("Segundos: "))

total_em_segundos = (((((dias*24) + horas)*60) + minutos)*60) + segundos

print(total_em_segundos)