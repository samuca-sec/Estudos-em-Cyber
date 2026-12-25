import random

x_vezes = int(input("Digite quantas vezes você quer girar o dado: "))
resultados = []

for num in range(x_vezes):
    resultado = random.randint(1, 6)
    resultados.append(resultado)

conta1 = 0
conta2 = 0
conta3 = 0
conta4 = 0
conta5 = 0
conta6 = 0

for num in resultados:
    if num == 1:
        conta1 = conta1 + 1
    elif num == 2:
        conta2 = conta2 + 1
    elif num == 3:
        conta3 = conta3 + 1
    elif num == 4:
        conta4 = conta4 + 1
    elif num == 5:
        conta5 = conta5 + 1
    elif num == 6:
        conta6 = conta6 + 1

print(f"Você girou o dado {x_vezes} vezes...")
print(f"Resultados: {' ,'.join(map(str, resultados))}")
print(f"Quantidade de vezes que cada número apareceu:")
print(f"1 - {conta1}")
print(f"2 - {conta2}")
print(f"3 - {conta3}")
print(f"4 - {conta4}")
print(f"5 - {conta5}")
print(f"6 - {conta6}")