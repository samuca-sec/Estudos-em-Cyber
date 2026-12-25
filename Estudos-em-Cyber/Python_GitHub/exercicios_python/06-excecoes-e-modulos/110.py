print('CALCULADORA EM PYTHON: USE (+, -, *, /)')

try:
    num1 = float(input("Digite um número: "))
    num2 = float(input("Digite o segundo número: "))
    operacao = input("Digite a operação: ")

    # --// FUNÇÃO
    def calcular_num(num1, num2, operacao):
        if operacao == "+":
            resultado = num1 + num2
        elif operacao == "-":
            resultado = num1 - num2
        elif operacao == "*":
            resultado = num1 * num2
        elif operacao == "/":
            resultado = num1 / num2
        else:
            print("Digite uma operação válida!")
            return None
        return resultado
    
    resultado = calcular_num(num1, num2, operacao)

except ValueError:
    print("Digite um número!")

except ZeroDivisionError:
    print("Não é possível dividir por 0.")

else:
    print(f"O resultado da operação é: {resultado:.2f}")

finally:
    print("Programa Encerrado!")