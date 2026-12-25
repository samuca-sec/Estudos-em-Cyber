produtos =[
    {"produto": "Chocolate", "preco": 10.50},
    {"produto": "Detergente", "preco": 8.25},
    {"produto": "Arroz", "preco": 20.00}
    ]

try:
    for numero, produto in enumerate(produtos, start=1):
        print(f"{numero}. {produto['produto']}")
    produto_nome = input("Digite o nome de um produto: ")
    produto_encontrado = next(produto for produto in produtos if produto['produto'] == produto_nome)
    

except StopIteration:
    print("Digite um nome válido!")

else:
    print(f"Esse é o preço do produto {produto_nome}: {produto_encontrado['preco']}")

finally:
    print("PROGRAMA FINALIZADO!")