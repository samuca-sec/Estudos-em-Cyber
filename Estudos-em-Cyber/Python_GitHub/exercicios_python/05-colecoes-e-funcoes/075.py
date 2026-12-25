frase = input("Digite uma frase: ")
letras = set(frase.upper())
vogais = {"A", "E", "I", "O", "U"}
frase_vogais = letras & vogais

if ' ' in letras:
    letras.remove(" ")

print(f"Letras Únicas: {letras}")
print(f"Vogais encontradas: {frase_vogais}")
print(f"Quantidade de letras diferentes: {len(letras)}")