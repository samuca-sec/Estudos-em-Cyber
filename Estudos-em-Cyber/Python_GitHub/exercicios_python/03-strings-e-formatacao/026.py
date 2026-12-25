palavra = input("Digite uma palavra: ")

print(f"Primeira letra: {palavra[0]}")
print(f"Última letra: {palavra[-1]}")

if len(palavra) % 2 != 0:
    meio = len(palavra) // 2
    print(f"Letra do meio: {palavra[meio]}")
else:
    print("A palavra tem tamanho par, então não tem letra do meio.")