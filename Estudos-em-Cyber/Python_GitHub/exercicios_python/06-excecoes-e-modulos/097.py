try:
    num1 = float(input("Digite um número: "))
    num2 = float(input("Digite outro número: "))
    
    # ------ FUNÇÃO --------
    
    def dividir(num1, num2):
        resultado = num1 / num2
        print(resultado)
        return resultado
    
    #-----------------------
    dividir(num1, num2)
    
except ValueError as errrovalor:
    print("Digite um número! Não digite outra coisa!")

except ZeroDivisionError as errozero:
    print("Não é possível dividir por zero!")