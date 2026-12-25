palavra = input("Digite uma palavra: ")
verificação = "A palavra é palindroma." if palavra.lower()[0::] == palavra.lower()[::-1] else "A palavra não é palindroma."
print(verificação)
print(palavra.lower())