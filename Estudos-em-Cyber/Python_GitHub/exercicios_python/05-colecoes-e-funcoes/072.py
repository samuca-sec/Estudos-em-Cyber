alunos = []
notas = []
medias = []
informacoes = []


for i in  range(5):
    aluno = input("Digite o nome do aluno: ")
    nota1 = int(input("Digite a primeira nota:"))
    nota2 = int(input("Digite a segunda nota:"))
    while nota1 > 10 or nota1 < 0 or nota2 > 10 or nota2 < 0:
        print('A nota do aluno não pode ser maior que 10 e nem menor que 0.')
        nota1 = int(input("Digite a primeira nota: "))
        nota2 = int(input("Digite a segunda nota: "))

    media = (nota1 + nota2) / 2
    tupla = (aluno, media)
    medias.append(media)
    informacoes.append(tupla)

maior_media = -1
aluno_melhor = ""

for aluno, media in informacoes:
    if media > maior_media:
        maior_media = media
        aluno_melhor = aluno

for aluno, media in informacoes:
    print(f"Aluno: {aluno} | Média: {media}")

print(f"Maior Média: {aluno_melhor} com {maior_media}.")