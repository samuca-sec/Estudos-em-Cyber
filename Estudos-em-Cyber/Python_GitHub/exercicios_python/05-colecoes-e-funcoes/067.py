lista = []

for item in range(5):
    item = input("Digite alguma coisa: ")
    lista.append(item)


print(f"Lista na ordem que você digitou: {lista}")
print(f"Lista em ordem alfabética com sorted: {sorted(lista)}")
print(f"Lista original, que você digitou: {lista}")
lista.sort()
print(f"Lista após a formatação do sort: {lista}")

# sorted(lista) devolve uma lista nova ordenada e não mexe na original.
# lista.sort() muda a própria lista. 