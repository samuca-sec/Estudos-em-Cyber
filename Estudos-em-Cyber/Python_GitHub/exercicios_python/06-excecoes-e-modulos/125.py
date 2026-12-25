import time

lista_1 = []
lista_2 = []
conta_num = 0

inicio_1 = time.perf_counter()

for i in range(1000000):
    lista_1.append(i)

fim_1 = time.perf_counter()
duracao_1 = fim_1 - inicio_1

inicio_2 = time.perf_counter()


while len(lista_2) < 1000000:
    lista_2.append(conta_num)
    conta_num = conta_num + 1
    

fim_2 = time.perf_counter()
duracao_2 = fim_2 - inicio_2

print(f"Duração do for: s {duracao_1:.2f}")
print(f"Duração do while: s {duracao_2:.2f}")

if duracao_1 < duracao_2:
    print("O método do for foi mais rápido do que o while!")
elif duracao_2 < duracao_1:
    print("O métoddo do while foi mais rápido do que o do for!")
else:
    print("Ambos levaram o mesmo tempo!")