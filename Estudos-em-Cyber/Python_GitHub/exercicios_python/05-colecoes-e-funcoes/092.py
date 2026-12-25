notas = []
contador = 0

# PEDIR NOTA ---

for i in range(3):
    contador = contador + 1
    nota = float(input(f"Digite sua {contador} nota: "))
    notas.append(nota)

# --- FUNÇÕES ---

def calcular_media():
    media = sum(notas) / len(notas)
    return media

def verificar_situacao():
    media = sum(notas) / len(notas)
    situacao = ""
    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5 and media < 7:
        situacao = "Recuperação"
    elif media < 5:
        situacao = "Reprovado"
    return situacao

# ----- IMPRESSÕES

print(f"Essa é sua média: {calcular_media():.2f}")
print(f"Essa é sua situação: {verificar_situacao()}")