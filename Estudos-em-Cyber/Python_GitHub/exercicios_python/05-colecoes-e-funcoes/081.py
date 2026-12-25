temperaturas = []

for i in range(7):
    temperatura = int(input("Digite a Temperatura do dia: "))
    temperaturas.append(temperatura)

temp_med = sum(temperaturas) / len(temperaturas)
maior_temp = max(temperaturas)
menor_temp = min(temperaturas)
contador_dias = 0
contador_30 = 0

for temperatura in temperaturas:
    if temperatura > temp_med:
        contador_dias = contador_dias + 1

for temperatura in temperaturas:
    if temperatura > 30:
        contador_30 = contador_30 + 1

print(f"Temperaturas Registradas: {temperaturas}")
print(f"Temperatura Média: {temp_med:.2f}")
print(f'Maior Temperatura: {maior_temp}')
print(f"Menor Temperatura: {menor_temp}")
print(f"Dias com Temperatura acima da Média: {contador_dias} Dias")
print(f"Ordem Crescente: {sorted(temperaturas)}")
print(f"Dias com Temperatura acima de 30 C°: {contador_30}")