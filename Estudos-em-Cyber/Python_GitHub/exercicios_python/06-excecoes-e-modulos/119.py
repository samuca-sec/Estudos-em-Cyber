import time

try:
    tarefa = input("Digite uma tarefa: ")
    tempo = int(input("Em quanto tempo essa tarefa será concluida?: "))
    conta_segundos = 0

    print(f"Tarefa iniciada: {tarefa}")
    print("Aguardando...")

    for s in range(tempo):
        time.sleep(1)
        conta_segundos = conta_segundos + 1
        print(conta_segundos)

    print("Sua tarefa foi Concluída!")

except ValueError:
    print("Digite um Tempo Válido!")