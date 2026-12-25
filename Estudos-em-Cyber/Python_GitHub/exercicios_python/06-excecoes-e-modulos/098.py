notas = []
conta_nota = 0

for i in range(3):
    nota_valida = False
    conta_nota += 1

    while not nota_valida:
        try:
            nota = float(input(f"Digite sua {conta_nota}º nota: "))

            if nota < 0 or nota > 10:
                print("Digite uma nota válida!")
            else:
                notas.append(nota)
                nota_valida = True

        except ValueError as error:
            print(f"ERRO! Digite um número válido. Motivo: {error}")

media_nota = sum(notas) / len(notas)

print(f"Essas são as notas: {notas}")
print(f"Essa é a média das notas: {media_nota:.2f}")