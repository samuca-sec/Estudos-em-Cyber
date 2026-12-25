n = int(input('Digite um número: '))
acumulador = 0

for linha in range(n):
    print("*", end=" ")
    acumulador = acumulador + 1
    for coluna in range(1, acumulador):
        print("*", end=" ")
    print()