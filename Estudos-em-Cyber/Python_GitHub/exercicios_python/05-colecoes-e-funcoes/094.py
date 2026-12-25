numeros = []

for i in range(5):
    num = int(input("Digite um número: "))
    numeros.append(num)

# -------- FUNÇÕES -----------
def calcular_media(numeros):
    media = sum(numeros) / len(numeros)
    return media

def encontra_maior(numeros):
    maior_num = numeros[0]
    for i in numeros:
        if i > maior_num:
            maior_num = i
    return maior_num

def encontra_menor(numeros):
    menor_num = numeros[0]
    for i in numeros:
        if i < menor_num:
            menor_num = i
    return menor_num

def contar_pares(numeros):
    conta_pares = 0
    for num in numeros:
        if num % 2 == 0:
            conta_pares = conta_pares + 1
    return conta_pares

# ------- Impressões ------

print(f"Média: {calcular_media(numeros)}")
print(f"Maior Número: {encontra_maior(numeros)}")
print(f"Menor Número: {encontra_menor(numeros)}")
print(f"Quantidade de Pares: {contar_pares(numeros)}")