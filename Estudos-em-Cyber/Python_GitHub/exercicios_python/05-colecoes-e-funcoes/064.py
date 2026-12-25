lista = []

for i in range(5):
    n = int(input("Digite um número: "))
    lista.append(n)

print(f"A soma da lista é de: {sum(lista)}")
print(f"A média da lista é de: {sum(lista) / len(lista)}")
print(f"O maior número da lista é: {max(lista)}")
print(f"O menor número da lista é: {min(lista)}")
print(lista)