import os
import unicodedata

def criar_slug(texto):
    """Transforma o nome da cidade num formato de link (ex: 'Porto' -> 'porto')."""
    nfkd = unicodedata.normalize('NFKD', texto)
    limpo = "".join([c for c in nfkd if not unicodedata.combining(c)])
    # Remove espaços, mete em minúsculas e remove carateres estranhos
    return limpo.lower().strip().replace(" ", "-")

def gerar_paginas():
    # 1. Tentar ler o modelo do site
    if not os.path.exists('zonas.html'):
        print("Erro: Não encontrei o ficheiro 'zonas.html' nesta pasta.")
        return

    with open('zonas.html', 'r', encoding='utf-8') as f:
        modelo = f.read()

    # 2. Tentar ler a lista de cidades
    if not os.path.exists('cidades.txt'):
        print("Erro: Não encontrei o ficheiro 'cidades.txt' nesta pasta.")
        return

    # 3. Processar cada cidade
    with open('cidades.txt', 'r', encoding='utf-8') as f:
        for linha in f:
            cidade = linha.strip()
            if not cidade:
                continue

            # Substitui {cidade} pelo nome real (ex: Gaia)
            conteudo_final = modelo.replace("{cidade}", cidade)

            # Define o nome do ficheiro (ex: abertura-portas-gaia.html)
            nome_arquivo = f"abertura-portas-{criar_slug(cidade)}.html"

            # Guarda o ficheiro na pasta atual
            with open(nome_arquivo, 'w', encoding='utf-8') as out:
                out.write(conteudo_final)
            
            print(f"✅ Criado: {nome_arquivo}")

if __name__ == "__main__":
    gerar_paginas()