numeros = []
numeros_repetidos = []

for numero in range(10):
    numero = int(input("Digite um número: "))
    if numero in numeros:
        numeros.append(numero)
    else: 
        numeros.append(numero)
        numeros_repetidos.append(numero)

print(f"Essa é sua lista original: {numeros}")
print(f"Essa é a sua lista sem números repetidos: {numeros_repetidos}")