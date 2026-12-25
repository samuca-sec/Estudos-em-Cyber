produtos = [
    {"nome": "Teclado", "preco": 120},
    {"nome": "Mouse", "preco": 60},
    {"nome": "Monitor", "preco": 850}
]

print(produtos[0]["nome"])
print(produtos[1]["nome"])
print(produtos[2]["nome"])

for nome in produtos:
    print(nome["nome"])

total = 0

for valor in produtos:
    total = total + valor["preco"]

print(total)