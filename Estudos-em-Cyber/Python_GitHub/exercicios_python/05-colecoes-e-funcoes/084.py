num1 = int(input("Digite o primeiro Número: "))
num2 = int(input("Digite o segundo Número: "))

# Funções: 
def soma(num1, num2):
    resultado = num1 + num2
    return resultado

def sub(num1, num2):
    resultado = num1 - num2
    return resultado

def mult(num1, num2):
    resultado = num1 * num2
    return resultado

def div(num1, num2):
    resultado = num1 / num2
    return resultado
# Fim das funções

print("=== CALCULADORA ===")
print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Divisão")

decisao = int(input("Digite a operação desejada: "))

while decisao > 4 or decisao < 1:
    print("Você digitou uma opção inexistente! Tente novamente.")
    decisao = int(input("Digite a operação desejada: "))

if decisao == 1:
    print(f"O Resultado da operação é de: {soma(num1, num2)}")
elif decisao == 2:
    print(f"O Resultado da operação é de: {sub(num1, num2)}")
elif decisao == 3:
    print(f"O Resultado da operação é de: {mult(num1, num2)}")
elif decisao == 4:
    if num2 == 0:
        print("Não é possível dividir por 0!")
    else:
        print(f"O Resultado da operação é de: {div(num1, num2)}")
