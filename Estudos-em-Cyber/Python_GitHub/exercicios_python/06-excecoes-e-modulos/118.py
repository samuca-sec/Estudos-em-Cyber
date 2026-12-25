import datetime
try:
    nome = input("Digite seu nome: ")
    data_nascimento = input(f"Olá {nome}! Digite sua data de nascimento no formato DD/MM/AAAA: ")
    data_nascimento_formatada = datetime.datetime.strptime(data_nascimento, "%d/%m/%Y")
    hoje = datetime.date.today()
    dias_passados = hoje - data_nascimento_formatada.date()
    proximo_aniversario = datetime.date(hoje.year, data_nascimento_formatada.month, data_nascimento_formatada.day)
    dias_prox_niver = proximo_aniversario - hoje
    anos = hoje.year - data_nascimento_formatada.year

    if (hoje.month, hoje.day) < (data_nascimento_formatada.month, data_nascimento_formatada.day):
        anos -= 1

    if (hoje.month, hoje.day) > (data_nascimento_formatada.month, data_nascimento_formatada.day):
        proximo_aniversario = datetime.date(hoje.year + 1, data_nascimento_formatada.month, data_nascimento_formatada.day)

    dias_prox_niver = proximo_aniversario - hoje

    print(f"Seu aniversário é: {data_nascimento_formatada.strftime('%d de %B de %Y')}")
    print(f"Se passaram {dias_passados.days} desde quando você nasceu!")
    print(f"Faltam {dias_prox_niver.days} dias para seu próximo aniversário")
    print(f"Você tem {anos} anos!")

except ValueError:
    print("Digite uma data válida!")