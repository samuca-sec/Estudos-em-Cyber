produto = input("Digite o nome do produto: ")
quantidade = int(input("Digite a quantidade do produto: "))
preco_unitario = float(input("Digite o preço unitário do produto: "))

subtotal = quantidade * preco_unitario
desconto = 0.0

if quantidade > 10:
    desconto = subtotal * 0.10

total = subtotal - desconto

print("-" * 31)
print(f"| {'Produto:':<12}{produto.upper():<15} |")
print(f"| {'Quantidade:':<12}{quantidade:>15} |")
print(f"| {'Subtotal:':<12}R$ {subtotal:>12.2f} |")
print(f"| {'Desconto:':<12}R$ {desconto:>12.2f} |")
print(f"| {'Total:':<12}R$ {total:>12.2f} |")
print("-" * 31)

if quantidade > 10:
    print("Você recebeu 10% de desconto!")
