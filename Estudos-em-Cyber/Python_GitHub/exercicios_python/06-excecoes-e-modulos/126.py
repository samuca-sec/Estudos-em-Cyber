import os

print(f"Seu diretório atual: {os.getcwd()}")
os.makedirs("Organizador", exist_ok=True)

textos = "Textos"
imagens = "Imagens"
outros = "Outros"

caminho_textos = os.path.join("Organizador", textos)
caminho_imagens = os.path.join("Organizador", imagens)
caminho_outros = os.path.join("Organizador", outros)

if os.path.exists(caminho_textos):
    print("A pasta textos já existe!")
else:
    print("A pasta textos foi criada!")
    os.makedirs(caminho_textos, exist_ok=True)

if os.path.exists(caminho_imagens):
    print("A pasta imagens já existe!")
else:
    print("A pasta imagens foi criada!")
    os.makedirs(caminho_imagens, exist_ok=True)

if os.path.exists(caminho_outros):
    print("A pasta outros já existe!")
else:
    print("A pasta outros foi criada!")
    os.makedirs(caminho_outros, exist_ok=True)

print(os.listdir("Organizador"))