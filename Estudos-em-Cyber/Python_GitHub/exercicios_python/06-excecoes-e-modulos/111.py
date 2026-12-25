try:
    num1 = int(input("Digite uma temperatura em celsius: "))

    # ----- FUNÇÃO ////-----
    def calcular_celsius(num1):
        resultado = num1 * 1.8 + 32
        return resultado
    
    resultado = calcular_celsius(num1)


except ValueError:
    print("Digite um Número Válido!")


else:
    print(f"O resultado da conversão é: {resultado}")

finally:
    print("Conversão finalizada!")