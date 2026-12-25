temperatura = float(input("Digite uma temperatura em Celsius: "))

def celsius_para_farenheit():
    farenheit = temperatura * 1.8 + 32
    return farenheit

print(F"A sua temperatura convertida para farenheit fica dessa forma: {celsius_para_farenheit():.2f}")