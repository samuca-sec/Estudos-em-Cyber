notas = []
nota_valida = False
conta_nota = 0

for i in range(3):
    conta_nota = conta_nota + 1
    nota_valida = False
    while not nota_valida:
        try:
            nota = float(input(f"Digite sua {conta_nota}º nota: "))
            if nota < 0 or nota > 10:
                print("Digite uma nota válida: ")
            else:
                notas.append(nota)
                nota_valida = True
        
        except ValueError:
            print("Digite um número!")

media = sum(notas) / len(notas)
if media >= 7:
    print("Você foi APROVADO!")
else:
    print("Você foi REPROVADO!")

print(f"Essa são suas notas: {', '.join(map(str, notas))}")
print(f"E essa é a sua média: {media:.2f}")