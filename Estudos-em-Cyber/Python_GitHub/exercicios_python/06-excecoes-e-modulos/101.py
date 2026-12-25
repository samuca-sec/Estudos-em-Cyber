try:
    num1 = int(input("Digite um número: "))
    num2 = int(input("Digite outro número: "))
    resultado = num1 / num2
    print(f"O resultado da divisão entre {num1} e {num2} é igual: {resultado}")
except ValueError:
    print("DIGITE UM VALOR VÁLIDO!")

except ZeroDivisionError:
    print("NÃO PODE SER DIVIDIDO POR ZERO!")