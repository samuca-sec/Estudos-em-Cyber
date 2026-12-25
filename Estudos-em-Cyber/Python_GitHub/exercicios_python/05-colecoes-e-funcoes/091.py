produtos = [
    {"nome": "Teclado", "preco": 120, "estoque": 5},
    {"nome": "Mouse", "preco": 60, "estoque": 8},
    {"nome": "Monitor", "preco": 850, "estoque": 2},
    {"nome": "Headset", "preco": 200, "estoque": 3}
]

# Produto mais caro
produto_mais = 0
produto_mais_caroD = {}

for mais_caro_produto in produtos:
    if mais_caro_produto["preco"] > produto_mais:
        produto_mais = mais_caro_produto["preco"]
        produto_mais_caroD = mais_caro_produto

print(f"Produto mais caro: {produto_mais_caroD['nome']}")

# Produto com maior estoque
produto_mais_estoque = 0
produto_mais_estoqueD = {}

for produto_estoque in produtos:
    if produto_estoque["estoque"] > produto_mais_estoque:
        produto_mais_estoque = produto_estoque["estoque"]
        produto_mais_estoqueD = produto_estoque

print(f"Produto com maior estoque: {produto_mais_estoqueD['nome']}")

# Valor total do estoque
valor_total = 0

for produto in produtos:
    valor_total += produto["preco"] * produto["estoque"]

print(f"Valor total do estoque: R$ {valor_total}")