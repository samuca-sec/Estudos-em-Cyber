notas = [7, 8, 5, 10, 6, 9]
media = sum(notas) / len(notas)

print(notas[0])
print(notas[-1])
print(sum(notas))
print(len(notas))
print(media)

for nota in notas:
    if nota > 7:
        print(nota, end=" ")