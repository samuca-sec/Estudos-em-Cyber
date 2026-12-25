n = int(input("Digite um número: "))

for linha in range(n):
    print('*', end=" ")
    for coluna in range(1, n):
        print("*", end=' ')
    print()
