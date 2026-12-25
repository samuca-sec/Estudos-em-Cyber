alunos = {
    "Samuel": 8.5 , 
    "Eduardo": 4.25 ,
    "Daniel": 6.0 }

try:
    print(", ".join(map(str, alunos)))
    nome_aluno = input("Digite o nome de um aluno para ver a nota dele: ")
    alunos[nome_aluno]

except KeyError:
    print("Esse nome não está no dicionário!")


else:
    print(f"Essa é a nota do aluno {nome_aluno}: {alunos[nome_aluno]}")

finally:
    print("Consulta finalizada!")