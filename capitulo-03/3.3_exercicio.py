# Complete a tabela a seguir utilizando a = True, b=False e c = True
a = True; b=False; c = True

print(
    "Expressão | Resultado\n" +
    f"a and a   | {a and a}\n" +
    f"b and b   | {b and b}\n" +
    f"not c     | {not c}\n" +
    f"not b     | {not b}\n" +
    f"not a     | {not a}\n" +
    f"a and b   | {a and b}\n" +
    f"b and c   | {b and c}\n" +
    f"a or c    | {a or c}\n" +
    f"b or c    | {b or c}\n" +
    f"c or a    | {c or a}\n" +
    f"c or b    | {c or b}\n" +
    f"c or c    | {c or c}\n" +
    f"b or b    | {b or b}\n"
)

# Expressão | Resultado
# a and a   | True
# b and b   | False
# not c     | False
# not b     | True
# not a     | False
# a and b   | False
# b and c   | False
# a or c    | True
# b or c    | True
# c or a    | True
# c or b    | True
# c or c    | True
# b or b    | False