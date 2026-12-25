import json

produtos = []
produto_valido = False
conta_produto = 1
num_produtos_v = False

while not num_produtos_v:
    try:
        num_produtos = int(input("Digite a quantidade de produtos que você quer cadastrar: "))

        if num_produtos <= 0:
            print("Você tem que cadastrar ao mínimo 1 produto!")
        else:
            num_produtos_v = True

        for i in range(num_produtos):
            produto_valido = False
            estoque_valido = False
            valor_valido = False
    
            while not produto_valido:
                try:
                    produto = dict(nome = input(f"Digite o nome do {conta_produto}º produto: "),
                    valor = float(input("Digite o valor do produto: ")),
                    estoque = int(input("Digite a quantidade de produtos no estouque: ")))
                    
                    if produto["valor"] <= 0:
                        print("O valor precisar ser de 1 para cima!")
                        valor_valido = False
                    else:
                        valor_valido = True

                    if produto["estoque"] <= 0:
                        print("O estoque precisar de de 1 para cima")
                        estoque_valido = False
                    else:
                        estoque_valido = True

                    if estoque_valido and valor_valido:
                        produtos.append(produto)
                        conta_produto = conta_produto + 1
                        produto_valido = True

                except ValueError:
                    print("Digite um valor vállido!")

    except ValueError:
        print("Digite um valor válido!")

with open("produtos.json", 'w', encoding='utf-8') as arquivo:
    json.dump(produtos, arquivo, indent=4, ensure_ascii=False)

with open("produtos.json", 'r', encoding='utf-8') as arquivo:
    dados_json = json.load(arquivo)

print(dados_json)

valor_total_true = 0
for i in dados_json:
    valor_total = i['valor'] * i['estoque']
    valor_total_true = valor_total_true + valor_total

print(f"O Valor Total do estoque inteiro é de: R$ {valor_total_true:.2f}")