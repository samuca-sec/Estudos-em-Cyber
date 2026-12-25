# O programa é uma calculadora que:
#   Pede 2 números ao usuário, a calculadora calcula a soma, subtração, multiplicação, divisão, divisão inteira, o resto da divisão dos números e a potência.
# Depois disso, imprimindo o resuiltado de todos esses cálculos.

num1 = float(input("Digite um número: "))
num2 = float(input("Digite mais um número: "))
soma = num1 + num2
sub = num1 - num2
mult = num1 * num2
poten = num1 ** num2

print(f"A soma de {num1} com {num2} é igual a {soma}")
print(f"A subtração de {num1} com {num2} é igual a {sub}")
print(f"A multiplicação de {num1} com {num2} é igual a {mult}")

# O if aqui embaixo serve para que o programa não quebre caso o segundo número for 0, por isso só aqui ele faz as divisões

if num2 != 0:
    div = num1 / num2
    int_div = num1 // num2
    resto = num1 % num2
    print(f"A divisão de {num1} com {num2} é igual a {div}")
    print(f"A divisão inteira de {num1} com {num2} é igual a {int_div}")
    print(f"O resto da divisão de {num1} e {num2} é igual a {resto}")
else:
    print("Não é possível dividir por zero.")

print(f"A potência de {num1} com {num2} é igual a {poten}")
