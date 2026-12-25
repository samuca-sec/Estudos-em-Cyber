n = int(input('Digite um número: '))
acumulador = 0
anum = 1

for linha in range(n):
    print(1, end="")
    acumulador = acumulador + 1
    anum = 1
    for coluna in range(1, acumulador):
        anum = anum + 1
        print(anum, end="")
    print()