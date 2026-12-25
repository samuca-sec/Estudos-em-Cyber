num1 = int(input("Digite um número: "))
num2 = int(input("Digite mais um número: "))
maior = (f'{num1} é maior que o {num2}') if num1 > num2 else (f'{num2} é maior que o {num1}')
print(maior)