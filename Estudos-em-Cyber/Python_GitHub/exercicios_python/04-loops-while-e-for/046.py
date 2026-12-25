idade = int(input("Digite sua idade: "))

while idade > 120 or idade < 0:
    print("Idade inválida! Digite novamente:")
    idade = int(input("Digite sua idade: "))

print(f"Idade registrada: {idade} Anos")