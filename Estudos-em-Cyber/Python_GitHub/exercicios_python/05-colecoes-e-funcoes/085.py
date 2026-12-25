quantidade_alunos = int(input("Quantos aluno serão cadastrados?: "))

while quantidade_alunos == 0:
    print("Você tem que colocar pelo menos 1 aluno!")
    quantidade_alunos = int(input("Quantos aluno serão cadastrados?: "))

contador_aluno = 0
notas = []

for i in range(quantidade_alunos):
    contador_aluno = contador_aluno + 1
    nota_aluno = int(input(f"Digite a nota do aluno {contador_aluno}: "))
    notas.append(nota_aluno)

nota_dasala = sum(notas)

# FUNÇÕES

def calcular_media(nota_dasala, contador_aluno):
    media_turma = nota_dasala / contador_aluno
    return media_turma

media_turma = calcular_media(nota_dasala, contador_aluno)

def maior_nota(notas):
    maior = max(notas)
    return maior

def menor_nota(notas):
    menor = min(notas)
    return menor

def acima_media(media_turma, notas):
    contar_media = 0
    for nota in notas:
        if nota > media_turma:
            contar_media = contar_media + 1
    return contar_media

def situacao(media_turma):
    if media_turma >= 7:
        return("APROVADA")
    else:
        return("REPROVADA")

# FIM DAS FUNÇÕES.

print("====== RESULTADO DA TURMA ======")
print(f"Notas: {", ".join(map(str, notas))}")
print(f"Maior Nota: {maior_nota(notas)}")
print(f"Menor Nota: {menor_nota(notas)}")
print(f"Média da Turma: {media_turma}")
print(f"Quantidade de Notas Acima da Média: {acima_media(media_turma, notas)}")
print(f"Situação: {situacao(media_turma)}")