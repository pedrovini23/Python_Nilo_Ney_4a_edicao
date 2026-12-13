# Variáveis do tipo lógico(booleano)

Verdadeiro(True)

Falso(False)

---

# Operadores relacionais

Para realizar comparações lógicas


| Operador |   Operação   | Símbolo matemático |
| :------: | :------------: | :------------------: |
|    ==    |    igual a    |          =          |
|    >    |   maior que   |          >          |
|    <    |   menor que   |          <          |
|    !=    |  diferende de  |          ≠          |
|    >=    | maior ou igual |          ≥          |
|    <=    | menor ou igual |          ≤          |

---

# Operadores Lógicos


| Operador Python | Operação |
| :-------------: | :--------: |
|       not       |    não    |
|       and       |     e     |
|       or       |     ou     |

O operador de negação (not) é um operador unitário. or (ou) e and (e) são operadores binários, precisando, assim, de dois operandos.

---

# Operador not

A operação de negação também é chamada de inversão, pois um valor verdadeiro negado se torna falso e vice-versa

Tabela verdade do operador **not**


| V                     | not V                 |
| --------------------- | --------------------- |
| **True** (verdadeiro) | **False** (falso)     |
| **False** (falso)     | **True** (verdadeiro) |

`>>> not True`
`False`
`>>> not False`
`True`

---

# Operador and

O operador **and** resulta verdadeiro apenas quando seus dois operandos forem verdadeiros


|    V₁    |    V₂    | V₁ and V₂ |
| :-------: | :-------: | :---------: |
| **True** | **True** |  **True**  |
| **True** | **False** |  **False**  |
| **False** | **True** |  **False**  |
| **False** | **False** |  **False**  |

---

# Operador or

A regra fundamental do operador **or** é que ele resulta em falso apenas se seus dois operandos também forem falsos.

Se apenas um de seus operandos for verdadeiro, ou se os dois forem, o resultado da operação será verdadeiro.


|    V₁    |    V₂    | V₁ or V₂ |
| :-------: | :-------: | :--------: |
| **True** | **True** |  **True**  |
| **True** | **False** |  **True**  |
| **False** | **True** |  **True**  |
| **False** | **False** | **False** |

# Expressão lógica ordem de preferencia

operador **not** primeiro, seguido do operador **and** e **or**

True or False and not True

True or False and False

True or False

True

Os operadores relacionais tambem podem ser utilizados em expressoes com operadores lógicos

nesses casos, os operadores relacionais devem ser avaliados primeiro
salario = 100 e idade = 20

salario > 1000 and idade > 18

100 > 1000 and 20 > 18

False and True

False

# Inversão de condições


| Condição | Inversa                                 |
| ---------- | --------------------------------------- |
| A          | not A                                   |
| A > B      | A <= B                                  |
| A < B      | A >=B                                   |
| A == B     | A != B                                  |
| A and B    | not (A and B)<br/> <br />not A or not B |
| A or B     | not (A or B)<br/> <br />not A and not B |

# Atribuição especiais

| Operador  | Exemplo  | Equivalência  |
|:-:|:-:|:-:|
| +=  | x += 1  | x = x + 1  |
| -=  | y -= 1  | y = y - 1  |
|  *=  | c *= 2  | c = c * 2  |
|  /=  | d /= 2  | d = d / 2  |
| **=  |  e **= 2  |e = e ** 2|
|//= | f //= 4  | f = f // 4  |
