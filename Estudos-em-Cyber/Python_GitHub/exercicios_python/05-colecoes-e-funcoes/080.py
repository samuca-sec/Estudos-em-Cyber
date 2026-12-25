vendas = []
dia = 0
contador_acmedia = 0

print("Digite o valor vendido no dia.")
for i in range(7):
    dia = dia + 1
    valor_vendido = int(input(f"Dia {dia}: "))
    vendas.append(valor_vendido)

total_semana = sum(vendas)
media_diaria = sum(vendas) / 7
maior_menorve = (max(vendas), min(vendas))


for i in vendas:
    if i > media_diaria:
        contador_acmedia= contador_acmedia + 1



print(f"Faturamento Total: R${total_semana:.2f}")
print(f"Média Diária: R${media_diaria:.2f}")
print(f"Maior Venda: R${maior_menorve[0]:.2f}")
print(f"Menor Venda: R${maior_menorve[1]:.2f}")
print(f"Dias acima da Média: {contador_acmedia}")
print(f"Vendas em ordem decrescente: {sorted(vendas, reverse = True)}")