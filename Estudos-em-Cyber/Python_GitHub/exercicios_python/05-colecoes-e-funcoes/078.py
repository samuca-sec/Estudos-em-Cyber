notas = []
media = 0

for i in range(5):
    nota = int(input('Digite suas notas: '))
    notas.append(nota)
    media = media + nota

print(f"A média da nota foi: {media / 5}")
print(f"A maior nota foi: {max(notas)}")
print(f"A menor nota foi: {min(notas)}")

if media / 5 >= 7:
    print("O aluno foi aprovado!")
else:
    print("O aluno foi reprovado!")

print(f"As notas em ordem crescentes: {sorted(notas)}")
