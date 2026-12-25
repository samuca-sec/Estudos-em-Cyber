lista_par = []
lista_impar = []
numeros = []

for n in range(6):
    n = int(input("Digite um número: "))
    numeros.append(n)

for n in numeros:
    if n % 2 == 0:
        lista_par.append(n)
    else:
        lista_impar.append(n)

print(f"Esses números são impares: {lista_impar}")
print(f"Esse números são pares: {lista_par}")