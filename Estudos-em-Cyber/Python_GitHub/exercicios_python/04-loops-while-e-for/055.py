# O código faz a tabuada dos números de 1 até 10 com os For's aninhados. O :4d serve para dar o espaço aos números e o end="" para alinha-los.

for linha in range(1, 11):
    print()
    for coluna in range(1, 11):
        coluna = coluna * linha
        print(f"{coluna:4d}", end='')
    print()