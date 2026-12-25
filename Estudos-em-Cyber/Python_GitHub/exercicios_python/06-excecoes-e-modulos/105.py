numeros = []
conta_num = 1
valido = False

for i in range(5):
    valido = False
    while not valido:
        try:
            num = int(input(f"Digite seu {conta_num}º: "))
            numeros.append(num)
            conta_num = conta_num + 1
            valido = True
                

        except ValueError:
            print("Digite um número inteiro!")

print(", ".join(map(str, numeros)))