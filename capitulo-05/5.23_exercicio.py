# Escreva um programa que leia um numero e verifique se é ou não um numero primo.
# Pata fazer essa verificação, calcule o resto da divisão do numero por 2 e depois por todos os numeros impares até o numero lido
# Se o resto de uma dessas divisões for igual a zero, o numero não é primo.
# Observe que 0 e 1 não são primos e que 2 é o unico numero primo que é par

numero = int(input("Digite um numero: "))

if numero <= 1:
    print("Não é primo")

else:
  if numero == 2:
    print("É primo")
  elif numero % 2 == 0:
    print("Não é primo")
  else:
      divisor = 3
      while divisor < numero:
        if numero % divisor == 0:
            break
        divisor += 2
      if divisor == numero:
          print("Primo")
      else:
          print("Não é primo")
