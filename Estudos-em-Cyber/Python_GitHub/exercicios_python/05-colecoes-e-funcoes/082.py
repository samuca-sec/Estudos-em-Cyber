votos_gerais = []
votos_validos = []
num_dos_candidatos = [1,2,3]
votos_1 = []
votos_2 = []
votos_3 = []
num_depessoas = int(input("Digite o número de pessoas que irão participar na votação: "))
num_dapessoa = 0
contador1 = 0
contador2 = 0
contador3 = 0
contador_invalido = 0

print("Os votos válidos são apenas 1, 2 e 3!")
for pessoa in range(num_depessoas):
    num_dapessoa = num_dapessoa + 1
    voto = int(input(f"Voto da Pessoa {num_dapessoa}: "))
    votos_gerais.append(voto)

for voto in votos_gerais:
    if voto == 1:
        contador1 = contador1 + 1
        votos_validos.append(voto)
        votos_1.append(voto)
    elif voto == 2:
        contador2 = contador2 + 1
        votos_2.append(voto)
        votos_validos.append(voto)
    elif voto == 3:
        contador3 = contador3 + 1
        votos_validos.append(voto)
        votos_3.append(voto)
    elif voto not in num_dos_candidatos:
        contador_invalido = contador_invalido + 1

candidatos_votos = [contador1, contador2, contador3]

if contador_invalido == len(votos_gerais):
    print("Todos os votos foram inválidos!")
    quit()

porc1 = contador1 / len(votos_validos) * 100
porc2 = contador2 / len(votos_validos) * 100
porc3 = contador3 / len(votos_validos) * 100

maior_voto = max(candidatos_votos)
quantos_maiores = 0

print(f"Ana: {contador1} Votos ({porc1}%)")
print(f"Bruno: {contador2} Votos ({porc2}%)")
print(f"Carlos: {contador3} Votos ({porc3}%)")


for voto_candidato in candidatos_votos:
    if voto_candidato == maior_voto:
        quantos_maiores = quantos_maiores + 1

for voto_canditado in candidatos_votos:
    if quantos_maiores > 1:
        print("Houve um Empate na votação!")
        break        
    elif max(candidatos_votos) == candidatos_votos[0]:
        print("Vencedor: Ana")
        break
    elif max(candidatos_votos) == candidatos_votos[1]:
       print("Vencedor: Bruno")
       break
    elif max(candidatos_votos) == candidatos_votos[2]:
        print("Vencedor: Carlos")
        break

print(f"Quantidade de votos inválidos: {contador_invalido}")