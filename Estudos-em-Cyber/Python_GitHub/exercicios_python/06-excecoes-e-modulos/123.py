import random

try:
    num_participantes = int(input("Digite o número de participantes que irão ser sorteados: "))
    participantes = []
    conta_parti = 0


    while num_participantes < 3:
        try:
            print("Você precisa cadastrar no mínimo 3 participantes!")
            num_participantes = int(input("Digite o número de participantes que irão ser sorteados: "))

        except ValueError:
            print("Digite um valor válido!")

    for i in range(num_participantes):
        conta_parti += 1
        participante = input(f"Digite o nome do {conta_parti}º participante: ")
        participantes.append(participante)

    sorteados = random.sample(participantes, 3)
    print(sorted(sorteados))

except ValueError:
    print("Digite um valor Válido!")