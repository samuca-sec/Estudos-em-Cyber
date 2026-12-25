produtos = [{"produto": "Leite", "valor": 8.50}, {"produto": "Chocolate", "valor": 12.50}, {"produto": "Refrigerante", "valor": 7.20}, {"produto": "Água", "valor": 1.50}]

for numero, produto in enumerate(produtos, start=1):
    print(f"{numero}- {produto}: {produto['valor']}R$")

valor_user = float(input("Digite o valor máximo que você quer pagar: "))
conta_produto = 0

for produto in produtos:
    if produto["valor"] < valor_user:
        print(produto)
        conta_produto = conta_produto + 1
    
print(f"Há {conta_produto} com o preço menor que {valor_user}.")