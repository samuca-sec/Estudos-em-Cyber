import datetime
try:
    compromisso = input("Digite um compromisso: ")
    data_compro = input("Agora digite a data dele no formato DD/MM/AAAA: ")
    data_comproA = datetime.datetime.strptime(data_compro, "%d/%m/%Y")
    hoje = datetime.date.today()
    dias_para_compromisso = (data_comproA.date() - hoje).days

    if dias_para_compromisso >= 0:
        print(f"Faltam {dias_para_compromisso} dias para o compromisso {compromisso}!")
    else:
        print(f"O seu compromisso {compromisso} já passou!")

except ValueError:
    print("Digite a data em DD/MM/AAAA! (Exemplo: 10/12/2000) ")