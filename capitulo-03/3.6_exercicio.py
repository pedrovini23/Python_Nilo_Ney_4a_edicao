# Escreva uma expressão que será utilizada para decidir se um aluno foi ou nao aprovado.
# Para ser aprovado, todas as médias do aluno devem ser maiores ou iguais a 7.
# Considere que o aluno cursa 3 matérias, e que a nota de uma esta armazenada nas seguintes variaveis:
#materia1, materia2, materia3

materia1 = 7
materia2 = 5
materia3 = 9

media = (materia1 + materia2 + materia3) / 3

aprovado = media >= 7

print(f"{media:.2f}")
print(aprovado)

#7.00
#True

