notas = []
valido = False
conta_nota = 0

for i in range(3):
    valido = False
    conta_nota = conta_nota + 1
    while not valido:
        try:
            nota = float(input(f"Digite sua {conta_nota}º: "))
            if nota > 10 or nota < 0:
                print("A nota deve estar entre 0 a 10!")
            else:
                notas.append(nota)
                valido = True
        except ValueError:
            print("Digite um número!")
print(f"Suas notas: {', '.join(map(str, notas))}")