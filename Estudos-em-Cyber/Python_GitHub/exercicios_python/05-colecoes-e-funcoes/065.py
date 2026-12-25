print("     LISTA DE COMPRAS")
print("1- Adicionar")
print("2- Remover")
print("3- Mostrar lista: ")
print("4- Sair")

escolha = int(input("Escolha uma opção: "))
lista = []

while escolha != 4:
    if escolha == 1:
        escolha_adicionar = (input("O que você quer adicionar?: "))
        lista.append(escolha_adicionar)
        print(f"Você adicionou {escolha_adicionar} a lista!")
    
    elif escolha == 2:
        escolha_remove = input("Digite o que você quer remover: ")
        if escolha_remove in lista:
            lista.remove(escolha_remove)
            print(f"O Item {escolha_remove} foi removido da Lista!")
        else:
            print("Esse item não está na lista!")
            
    elif escolha == 3:
        if lista == []:
            print("A lista está vazia!")
        else:  
            print("Essa é sua lista atual: ")
            print(lista)

    else:
        print("Escolha inválida!")

    escolha = int(input("Escolha uma opção: "))
print("Até logo!")