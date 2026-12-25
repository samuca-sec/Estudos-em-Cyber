n = int(input("Digite um número: "))
contador = 1
total = 0

while contador <= n:
    total = total + contador
    contador = contador + 1

print(f"A soma de 1 até {n} é {total}")