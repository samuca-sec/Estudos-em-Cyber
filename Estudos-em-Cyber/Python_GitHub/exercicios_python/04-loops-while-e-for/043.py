n = int(input("Digite um número: "))
multiplicador = 0
contador = multiplicador * n

while contador != n * 10:
    multiplicador += 1
    contador = multiplicador * n
    print(contador)

