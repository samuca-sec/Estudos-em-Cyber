nota = float(input("Qual foi sua nota?: "))

if nota < 0 or nota > 10:
    print("Nota inválida.")
elif nota >= 7:
    print("Você está aprovado!")
elif nota >= 5:
    print("Você está de recuperação!")
else:
    print("VOCÊ FOI REPROVADO!")
