total = 0
total_doaluno = 0
aluno = 0
nota = 0
num_nota = 0
média_aluno = 0
divisor_média_sala = 12
diviosr_média_aluno = 4

for alunos in range(1, 4):
    total_doaluno = 0
    nota = 0
    aluno = aluno + 1 
    num_nota = 0
    print(f"Aluno {aluno}")
    for numero_nota in range(1, 5):
        nota = float(input("Digite sua nota: "))
        total = total + nota
        total_doaluno = total_doaluno + nota
        num_nota = num_nota + 1
        print(f"Nota {num_nota}: {nota}")
    média_aluno = total_doaluno / diviosr_média_aluno
    print(f"Média do aluno: {média_aluno}")

média_turma = total
print(f"Média da turma: {média_turma / divisor_média_sala}")