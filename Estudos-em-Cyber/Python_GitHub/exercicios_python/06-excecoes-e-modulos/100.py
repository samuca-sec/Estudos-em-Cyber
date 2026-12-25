try:
    produto_preco = float(input("Digite o preço do produto: "))
    print(f"O preço do produto é: {produto_preco:.2f}")
except ValueError:
    print("DIGITE UM VALOR VÁLIDO")