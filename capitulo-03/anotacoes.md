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

| V₁  | V₂  |  V₁ and V₂  |
|:-:|:-:|:-:|
| **True**  | **True**  | **True**  |
| **True** | **False** | **False** |
| **False** | **True** |**False** |
| **False**  | **False**  |**False** |

---

# Operador or

A regra fundamental do operador **or** é que ele resulta em falso apenas se seus dois operandos também forem falsos.

Se apenas um de seus operandos for verdadeiro, ou se os dois forem, o resultado da operação será verdadeiro.

| V₁  | V₂  | V₁ or V₂  |
|:-:|:-:|:-:|
| **True**  | **True**  |  **True**  |
| **True**  | **False**  |**True** |
| **False**  | **True**  |**True** |
| **False**  | **False**  |**False** |

# Expressão lógica ordem de preferencia

operador **not** primeiro, seguido do operador **and** e **or**

<p>
True or False and <u>not True</u>

True or <u>False and False</u>

<u>True or False</u>

True
</p>
