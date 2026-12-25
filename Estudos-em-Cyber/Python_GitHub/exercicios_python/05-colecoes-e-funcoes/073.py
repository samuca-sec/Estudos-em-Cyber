numeros = []

for i in range(10):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

nums_nrepetidos = set(numeros)

print(numeros)
print(nums_nrepetidos)
print(f"Qunatidade de números diferentes: {len(nums_nrepetidos)}")