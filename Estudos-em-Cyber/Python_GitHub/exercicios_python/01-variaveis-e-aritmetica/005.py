preco = float(input("Digite o preço do produto: "))
desconto = preco * 0.15
precofinal = preco - desconto
print(f"O valor do desconto de 15% é de R$ {desconto:.2f}.")
print(f"O preço final do produto com o desconto é de R$ {precofinal:.2f}.")
