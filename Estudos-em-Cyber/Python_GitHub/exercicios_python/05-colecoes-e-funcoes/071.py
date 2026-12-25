num1_inp = int(input("Digite um número: "))
num2_inp = int(input("Digite outro número: "))
nums = (num1_inp, num2_inp)

num1, num2 = nums

print()
print('Antes da troca: ')
print(f"Primeiro número: {num1}")
print(f"Segundo número: {num2}")

num2, num1 = num1, num2

print()
print('Depois da troca: ')
print(f"Primeiro número: {num1}")
print(f"Segundo número: {num2}")