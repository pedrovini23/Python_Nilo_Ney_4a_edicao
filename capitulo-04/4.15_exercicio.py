# Reescrevao programa com if-elif-else

print("Use . ao invés de : para declarar os minutos")
hora = float(input("Digite a hora atual: "))

if hora < 12:
    print("Bom dia!")
elif hora >= 12 and hora <= 18:
    print("Boa tarde!")
else :
    print("Boa noite!")