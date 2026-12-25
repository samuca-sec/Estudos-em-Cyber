alunos_python = []
alunos_java = []

for i in range(5):
    aluno_p = input("Digite o nome de um aluno que estuda Python: ")
    alunos_python.append(aluno_p)

for i in range(5):
    aluno_j = input("Digite o nome de um aluno que estuda Java: ")
    alunos_java.append(aluno_j )

alunos_p_set = set(alunos_python)
alunos_j_set = set(alunos_java)

print(f"Todos alunos: {alunos_j_set | alunos_p_set}")
print(f"Alunos que estudam as duas linguagens: {alunos_j_set & alunos_p_set}")
print(f"Alunos que estudam somente Python: {alunos_p_set - alunos_j_set}")
print(f"Alunos que estudam somente Java: {alunos_j_set - alunos_p_set}")