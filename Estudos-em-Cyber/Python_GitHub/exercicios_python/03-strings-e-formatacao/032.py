valor = float(input("Digite um valor: "))

texto = f"{valor:,.2f}"          
texto = texto.replace(",", "X")  
texto = texto.replace(".", ",")  
texto = texto.replace("X", ".")  
print(f"O valor convertido a reais é de: R$ {texto}")