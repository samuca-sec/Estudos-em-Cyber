valido = False

while not valido:
    try:
        num = int(input("Digite um número: "))

        if num <= 0:
            print("Digite um número positivo!")
        else:
            valido = True

    except ValueError:
        print("Você precisa digitar um número!")

print(f"Número válido: {num}")