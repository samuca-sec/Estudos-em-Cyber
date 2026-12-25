num_itens = int(input("Digite o número de produtos para cadastrar: "))
produtos = []

# ------------- FUNÇÕES --------------

def cadastrar_produto():
    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto: "))
    estoque = int(input("Digite a quantidade em estoque: "))

    produto = {
        "nome": nome,
        "preço": preco,
        "estoque": estoque
    }

    return produto


def calcular_valor_estoque(produto):
    valor_total = produto["estoque"] * produto["preço"]
    return valor_total

# ------------- CADASTRO --------------

for i in range(num_itens):
    produtos.append(cadastrar_produto())

# ------------- CÁLCULO --------------

valor_total = 0

for produto in produtos:
    valor_total += calcular_valor_estoque(produto)

print(f"\nValor total do estoque: R$ {valor_total:.2f}")