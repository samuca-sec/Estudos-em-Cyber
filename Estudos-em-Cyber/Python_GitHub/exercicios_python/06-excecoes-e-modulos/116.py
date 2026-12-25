import math
try:
    num_user = float(input("Digite um número: "))

    print(f"A raiz quadrada do número é: {math.sqrt(num_user)}")
    print(f"O valor arredondado para cima do número é: {math.ceil(num_user)}")
    print(f"O valor arredondado para baixo do número é: {math.floor(num_user)}")
    print(f"O valor absoluto do número é: {math.fabs(num_user)}")
    print(f"O valor ao quadrado do número é: {math.pow(num_user, 2)}")

except ValueError:
    print("O número não pode ser negativo!")