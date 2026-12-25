produtos = []

print("CADASTRE 3 PRODUTOS.")

try:
    for i in range(3):
        produto_user = dict(
        produto = input("Digite o nome do produto: "),
        preco = float(input("Digite o preço do produto: ")))
        produtos.append(produto_user)

    for numero, produto in enumerate(produtos, start=1):
        print(f"{numero}, {produto['produto']}")
    produto_nome = input("Digite o nome do produto para consultar o preço: ")
    produto_encontrado = next(produto for produto in produtos if produto_nome == produto['produto'])

except StopIteration:
    print("Digite um produto válido!")

except ValueError:
    print("Digite um preço válido!")

else:
    print(f"Esse é o preço do produto: {produto_encontrado['preco']}")

finally:
    print("FIM DO PROGRAMA!")