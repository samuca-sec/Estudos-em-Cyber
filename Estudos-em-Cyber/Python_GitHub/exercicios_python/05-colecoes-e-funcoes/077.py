num_itens = int(input("Digite quantos produtos você cadastrar (No máximo 5): "))
lista_item = {}

if num_itens > 5:
    print("Você só pode cadastrar no máximo 5 itens.")
    quit()
elif num_itens <= 0:
    print("Você precisa no mínimo cadastrar 1 item.")
    quit()

for i in range(num_itens):
    nome_produto = input("Digite o nome do produto: ")
    valor = float(input("Digite o valor do produto: "))
    lista_item[nome_produto] = valor

for nome_produto, valor in lista_item.items():
    print(f"Produto: {nome_produto} | Valor: R${valor:.2f}")

print(lista_item)