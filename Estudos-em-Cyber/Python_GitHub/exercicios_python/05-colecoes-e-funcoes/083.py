numeros = []
numeros_repetidos = 0

for i in range(10):
    num = int(input("Digite um número: "))
    if num in numeros:
        numeros_repetidos = numeros_repetidos + 1
    numeros.append(num)

    

nums_distintos = set(numeros)
nums_pares = []
nums_impares = []
maior_num = max(numeros)
menor_num = min(numeros)

for numero in numeros:
    if numero % 2 == 0:
        nums_pares.append(numero)
    elif numero % 2 == 1:
        nums_impares.append(numero)


print(f"Lista original: {numeros}")
print(f"Números Distintos: {nums_distintos}")
print(f"Pares: {nums_pares}")
print(f"Impares: {nums_impares}")
print(f"Quantidade de Números Repetidos: {numeros_repetidos}")
print(f"Maior: {maior_num}")
print(f"Menor: {menor_num}")
nums_distintos = list(nums_distintos)
print(f"Distintos em ordem Crescente: {sorted(nums_distintos)}")