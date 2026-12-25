print(" CALCULADORA")
print("1 - Somar +")
print("2 - Subtrair -")
print("3 - Multiplicar *")
print("4 - Dividir /")
print("5 - Sair")

resposta = input("Escolha: ")

while resposta != "5":
    if resposta == "1":
        num1 = float(input("Digite o 1º número: "))
        num2 = float(input("Digite o 2º número: "))
        resultado = num1 + num2
        print(f"Resultado: {resultado}")
    elif resposta == "2":
        num1 = float(input("Digite o 1º número: "))
        num2 = float(input("Digite o 2º número: "))
        resultado = num1 - num2
        print(f"Resultado: {resultado}")
    elif resposta == "3":
        num1 = float(input("Digite o 1º número: "))
        num2 = float(input("Digite o 2º número: "))
        resultado = num1 * num2
        print(f"Resultado: {resultado}")
    elif resposta == "4":
        num1 = float(input("Digite o 1º número: "))
        num2 = float(input("Digite o 2º número: "))
        if num2 == 0:
            print("Não é possível dividir por 0!")
        else:
            resultado = num1 / num2
            print(f"Resultado: {resultado}")
    else:
        print("Opção inválida!")
    
    resposta = input("Escolha: ")

print("Até logo!")

    