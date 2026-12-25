frase = input("Digite uma frase: ")
frase_maiuscula = frase.upper()
letras = set(frase_maiuscula)
vogais = {"A", "E", "I", "O", "U"}
frase_vogais = letras & vogais

if " " in letras:
    letras.remove(" ")

quanti_diferentes = len(letras)

print(f"A frase digitado contém {len(frase_maiuscula)} caracteres.")
print(f"A frase tem essas letras: {letras}")
print(f"Vogais encontradas: {frase_vogais}")
print(f"A frase tem {quanti_diferentes} de letras diferentes.")


if frase_maiuscula.replace(" ", "") == frase_maiuscula.replace(" ", "")[::-1]:
    print("Essa palavra é palindroma!")
else:
    print("Essa palavra não é palíndroma!")

