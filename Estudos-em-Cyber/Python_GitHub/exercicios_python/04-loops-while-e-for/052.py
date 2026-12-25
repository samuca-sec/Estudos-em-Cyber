num = int(input("Digite  um número: "))
acumulador = 1
n = 1

for n in range(1, num + 1):
    acumulador = n * acumulador
    print(n, acumulador)

print(acumulador)