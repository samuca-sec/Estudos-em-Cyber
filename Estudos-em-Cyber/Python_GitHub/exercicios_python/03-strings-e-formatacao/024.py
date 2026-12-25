email = input("Digite seu email: ")
email_verificado = '@' in email and email.endswith(".com")
if email_verificado == True:
    print(f" O email {email} está correto!")
else:
    print(f" O email {email} não foi escrito corretamente!")