funcionarios = []
conta_fun = 0
conta_nom_car = 0
titulo_final = "RESUMO DO CADASTRO"

print("CADASTRE 3 FUNCIONÁRIOS")

# ------ FUNÇÕES ------ -/ / / / / / 
def cadastrar_funcionario():
    acumulado_salario = 0
    media_geral = 0
    funcionario = dict(nome = input("Digite o nome do funcionário: "), 
    idade = int(input("Digite a idade do funcionário: ")),
    salario = float(input("Digite o salário do funcionário: ")),
    cargo = input("Digite o cargo do funcionário: "))
    funcionarios.append(funcionario)
    acumulado_salario = funcionario["salario"] + acumulado_salario
    media_geral = funcionario["salario"] + media_geral
    return funcionario
# ---------------------------------------------

for i in range(3):
    conta_fun = conta_fun + 1
    print(f"FUNCIONÁRIO {conta_fun}: ")
    cadastrar_funcionario()

acumulado_salario = 0
media_geral = 0
maior_salario = funcionarios[0]

for i in funcionarios:
    acumulado_salario = acumulado_salario + i["salario"]
    if i["salario"] > maior_salario["salario"]:
        maior_salario = i


media_geral = acumulado_salario / conta_fun

print(f"{titulo_final:=^30}")
for funci in funcionarios:
    conta_nom_car = conta_nom_car + 1
    print(f"Nome e cargo do {conta_nom_car} Funcionário: {funci["nome"]}, {funci["cargo"]}")
print(f"Média do salário geral: {media_geral:.2f}")
print(f"Maior salário: Nome: {maior_salario["nome"]} Salário: {maior_salario["salario"]:.2f}")
