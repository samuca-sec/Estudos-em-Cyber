numeros = []

for numero in range(5):
    n = int(input("Digite um número: "))
    numeros.append(n)

maior_n = numeros[0]

for posicao, numero in enumerate(numeros):
    if numero > maior_n:
        maior_n = numero
        maior_posi = numeros.index(maior_n)

maior_posi = posicao

print(f"Aqui está a lista completa: {numeros}")
print(f"Esse é a posição do maior número da lista: {maior_posi + 1}")
print(f"Esse é o maior número da lista: {maior_n}")