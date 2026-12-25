frase = input("Digite uma frase: ")
vogais = "AEIOU"
contador = 0

for letra in frase.upper():
    if letra in vogais:
        contador = contador + 1

print(contador)