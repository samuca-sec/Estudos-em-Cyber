import json

alunos = []
conta_aluno = 1
aluno_valido = True
idade_valida = True
nota_valida = True

for i in range(3):
    aluno_valido = False
    while  aluno_valido == False:
        try:
            nota_valida = False
            idade_valida = False
            aluno = dict(nome = input(f"Digite o nome do {conta_aluno}º aluno: "),
            idade = int(input(f"Digite a idade do {conta_aluno}º aluno: ")),
            nota = float(input(f"Digite a nota do {conta_aluno}º aluno: ")))
            
            if aluno["nota"] > 10 or aluno["nota"] < 0:
                print("A nota tem que estar entre 0 a 10!")
            else:
                nota_valida = True

            if aluno["idade"] > 100 or aluno["idade"] < 1:
                print("A idade tem que estar entre 1 a 100!")
            else:
                idade_valida = True

            if nota_valida and idade_valida:
                alunos.append(aluno)
                aluno_valido = True
                conta_aluno = conta_aluno + 1

        except ValueError:
            print("Digite um valor válido!")

    print(f"O aluno {aluno['nome']} foi cadastrado!")

with open("alunos.json", "w", encoding="utf-8") as arquivo:
    json.dump(alunos, arquivo, indent=4, ensure_ascii=False)

print("Dados recuperados do arquivo com json: ")

with open("alunos.json", "r", encoding="utf-8") as arquivo:
    dados_recuperados = json.load(arquivo)

print(dados_recuperados)