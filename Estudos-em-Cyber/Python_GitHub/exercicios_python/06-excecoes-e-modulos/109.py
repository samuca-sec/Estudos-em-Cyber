numeros = []
conta_num = 0

while True:
    try:
        conta_num = conta_num + 1
        num = int(input(f"Digite seu {conta_num}º número: "))
        print("Digite 0 para encerrrar o loop")
        if num == 0:    
            print("O loop foi encerrado")
            break
        else:
            numeros.append(num)
    except ValueError:
        print("Digite um número válido!")
        conta_num = conta_num - 1

quantidade = len(numeros)
if quantidade == 0:
    print("Não há números para calcular a média!")
    quit()

soma_numeros = sum(numeros)
media_numeros = sum(numeros) / len(numeros)

print(f"Números digitados: {' , '.join(map(str, numeros))}")
print(f"Quantidade de números: {quantidade}")
print(f"A soma dos números: {soma_numeros}")
print(f"A média  dos números: {media_numeros}")
