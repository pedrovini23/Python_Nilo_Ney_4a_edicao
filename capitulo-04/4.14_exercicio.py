# Reescreava o programa com if-elif-else

a = int(input("Digite um numero: "))

if a < 10:
    print("a é menor que 10")
elif a >= 10 and a < 20:
    print("a é maior que 10 e menor que 20")
else:
    print(f"{a} é maior que 20")