"""
Gera as páginas de zona (abertura-portas-<zona>.html) a partir do modelo zonas.html
e da lista cidades.txt (organizada por concelho), e atualiza o sitemap.xml do site.

Como usar (dentro da pasta zonas):
    python zonas.py

Cada página recebe texto próprio (o Google penaliza páginas iguais em que só muda o nome
da cidade) e links para as zonas vizinhas do mesmo concelho.
"""
import os
import unicodedata
from datetime import date
from html import escape

SITE = "https://www.imperiodaschaves.pt"


def criar_slug(texto):
    """Transforma o nome da cidade num formato de link (ex: 'São Félix' -> 'sao-felix')."""
    nfkd = unicodedata.normalize('NFKD', texto)
    limpo = "".join([c for c in nfkd if not unicodedata.combining(c)])
    return limpo.lower().strip().replace(" ", "-")


# ---------- Português: "em Gaia", "no Porto", "na Maia" ----------

MASCULINO = {"Porto", "Minho", "Cávado", "Bonfim", "Bairro", "Olival", "Vale"}
FEMININO = {"Póvoa de Varzim", "Maia", "Foz do Douro", "Madalena", "Senhora da Hora", "Lagoa", "Costa",
            "Cruz", "Vitória", "Mealhada", "Ponte"}


def em(nome):
    if nome in MASCULINO:
        return f"no {nome}"
    if nome in FEMININO:
        return f"na {nome}"
    return f"em {nome}"


def de(nome):
    if nome in MASCULINO:
        return f"do {nome}"
    if nome in FEMININO:
        return f"da {nome}"
    return f"de {nome}"


# ---------- Concelhos vizinhos (para as páginas de sede de concelho) ----------

# Página principal de cada concelho (o nome da zona em cidades.txt)
SEDE = {"Vila Nova de Gaia": "Gaia"}

VIZINHOS = {
    "Vila Nova de Gaia": ["Porto", "Espinho", "Santa Maria da Feira", "Gondomar"],
    "Porto": ["Gaia", "Matosinhos", "Maia", "Gondomar"],
    "Matosinhos": ["Porto", "Maia", "Vila do Conde"],
    "Maia": ["Porto", "Matosinhos", "Valongo", "Santo Tirso", "Vila do Conde"],
    "Vila do Conde": ["Póvoa de Varzim", "Matosinhos", "Maia"],
    "Póvoa de Varzim": ["Vila do Conde", "Esposende", "Barcelos"],
    "Gondomar": ["Porto", "Valongo", "Gaia", "Paredes"],
    "Valongo": ["Gondomar", "Maia", "Paredes", "Santo Tirso"],
    "Paredes": ["Valongo", "Paços de Ferreira", "Lousada", "Gondomar"],
    "Lousada": ["Paredes", "Paços de Ferreira"],
    "Paços de Ferreira": ["Paredes", "Lousada", "Santo Tirso"],
    "Santo Tirso": ["Maia", "Valongo", "Paços de Ferreira", "Vila Nova de Famalicão", "Guimarães"],
    "Espinho": ["Gaia", "Santa Maria da Feira", "Ovar"],
    "Santa Maria da Feira": ["Espinho", "Gaia", "São João da Madeira", "Ovar", "Oliveira de Azeméis"],
    "São João da Madeira": ["Santa Maria da Feira", "Oliveira de Azeméis"],
    "Oliveira de Azeméis": ["São João da Madeira", "Santa Maria da Feira", "Ovar", "Estarreja"],
    "Ovar": ["Espinho", "Santa Maria da Feira", "Estarreja", "Oliveira de Azeméis"],
    "Estarreja": ["Ovar", "Oliveira de Azeméis"],
    "Braga": ["Guimarães", "Vila Nova de Famalicão", "Barcelos"],
    "Guimarães": ["Braga", "Vila Nova de Famalicão", "Santo Tirso"],
    "Vila Nova de Famalicão": ["Braga", "Barcelos", "Santo Tirso", "Guimarães"],
    "Barcelos": ["Braga", "Esposende", "Vila Nova de Famalicão", "Póvoa de Varzim"],
    "Esposende": ["Barcelos", "Braga", "Póvoa de Varzim"],
    "Regiões": ["Braga", "Guimarães", "Vila Nova de Famalicão", "Barcelos", "Esposende"],
}

# ---------- Textos escritos à mão para as zonas principais ----------

INTROS = {
    "Gaia": [
        "A Império Das Chaves é de Gaia: a nossa loja fica em Arcozelo, na Av. João Paulo II, 754. "
        "Fazemos abertura de portas 24 horas por dia em todas as freguesias de Vila Nova de Gaia, "
        "de Canidelo e Afurada até Avintes, Crestuma e São Félix da Marinha.",
        "Ficou com a chave dentro de casa, partiu a chave na fechadura ou perdeu as chaves? "
        "Ligue-nos a qualquer hora, também ao fim de semana e feriados.",
    ],
    "Vila Nova de Gaia": [
        "Somos uma empresa de Vila Nova de Gaia, com loja em Arcozelo (Av. João Paulo II, 754) e 25 anos de experiência. "
        "Abrimos portas 24 horas por dia em todo o concelho: Mafamude, Santa Marinha, Oliveira do Douro, Valadares, "
        "Madalena, Canidelo, Vilar do Paraíso e restantes freguesias.",
        "Além das aberturas, trocamos fechaduras e cilindros, reparamos portas blindadas e duplicamos chaves e comandos na loja.",
    ],
    "Arcozelo": [
        "A nossa loja fica em Arcozelo, na Av. João Paulo II, 754. Para quem mora em Arcozelo, "
        "Gulpilhares, Valadares ou São Félix da Marinha estamos mesmo ao lado, por isso é aqui que "
        "chegamos mais depressa quando fica com a porta fechada.",
        "De segunda a sábado pode também passar pela loja para duplicar chaves de casa ou do carro, "
        "programar comandos de garagem ou escolher uma fechadura nova.",
    ],
    "Porto": [
        "Fazemos abertura de portas 24 horas no Porto, em todas as freguesias da cidade: da Baixa e Cedofeita "
        "a Paranhos, Ramalde, Campanhã, Bonfim, Foz do Douro e Aldoar.",
        "Abrimos portas de apartamentos, moradias, escritórios e lojas, e sempre que possível sem danificar a porta "
        "ou a fechadura. Se for preciso, trocamos o cilindro no momento.",
    ],
    "Matosinhos": [
        "Precisa de abrir uma porta em Matosinhos? Estamos disponíveis 24 horas por dia em Matosinhos, "
        "Leça da Palmeira, Senhora da Hora, Custóias, Leça do Balio, Perafita e Lavra.",
        "Fazemos também troca de fechaduras e cilindros, para ficar com a casa segura logo a seguir à abertura.",
    ],
    "Maia": [
        "Fazemos abertura de portas 24 horas na Maia e em todo o concelho: Águas Santas, Pedrouços, "
        "Castêlo da Maia, Moreira, Vila Nova da Telha, Folgosa e Milheirós.",
        "Casas, garagens, escritórios e armazéns: abrimos a porta e, se precisar, trocamos a fechadura no mesmo serviço.",
    ],
    "Gondomar": [
        "Abrimos portas 24 horas em Gondomar e Rio Tinto, a qualquer hora do dia ou da noite.",
        "Se ficou trancado fora de casa, ligue-nos: vamos ter consigo e abrimos a porta com o menor dano possível.",
    ],
    "Espinho": [
        "Espinho fica muito perto da nossa loja em Arcozelo, por isso chegamos rápido a Espinho, Silvalde, "
        "Anta, Paramos e Guetim.",
        "Abertura de portas 24 horas, troca de fechaduras e duplicação de chaves para casas, apartamentos e comércio.",
    ],
    "Santa Maria da Feira": [
        "Fazemos abertura de portas 24 horas em Santa Maria da Feira e nas freguesias do concelho, como "
        "Lourosa, Fiães, Argoncilhe, Arrifana, Mozelos e Santa Maria de Lamas.",
        "Também trocamos fechaduras e cilindros e reparamos portas blindadas.",
    ],
    "Braga": [
        "Também fazemos abertura de portas em Braga e nas freguesias à volta da cidade, como Gualtar, "
        "Maximinos, São Victor, São Vicente, Nogueira e Real.",
        "Ligue-nos e dizemos-lhe logo quanto tempo demoramos a chegar.",
    ],
}

VARIANTES_FREGUESIA = [
    "Ficou com a porta trancada ou perdeu as chaves {em_cidade}? A Império Das Chaves faz abertura de portas "
    "24 horas por dia {em_cidade} e em todo o concelho {de_concelho}, sem danificar a porta sempre que possível.",
    "{Em_cidade}, no concelho {de_concelho}, estamos disponíveis 24 horas por dia para abrir portas de casas, "
    "apartamentos, garagens e estabelecimentos comerciais.",
    "Precisa de um serralheiro {em_cidade}? Fazemos abertura de portas a qualquer hora, também ao fim de semana "
    "e feriados, {em_cidade} e nas restantes freguesias {de_concelho}.",
]

SEGUNDO_PARAGRAFO = [
    "Além das aberturas, trocamos fechaduras e cilindros, tratamos de portas blindadas, duplicamos chaves de casa "
    "e do carro e programamos comandos de garagem. Temos 25 anos de experiência e loja em Arcozelo, Vila Nova de Gaia.",
    "Depois de abrir a porta podemos trocar o cilindro no momento, para ficar com a casa segura. "
    "Somos uma empresa com 25 anos de experiência, com loja na Av. João Paulo II, 754, em Arcozelo.",
    "Também fazemos duplicação de chaves, chaves auto, fechaduras para portas blindadas e comandos de portões. "
    "Ligue para o 938 283 498 a qualquer hora.",
]


def ler_cidades():
    """Lê cidades.txt e devolve [(zona, concelho), ...] pela ordem do ficheiro."""
    zonas, concelho = [], None
    with open('cidades.txt', 'r', encoding='utf-8') as f:
        for linha in f:
            linha = linha.strip()
            if not linha:
                continue
            if linha.startswith('#'):
                titulo = linha.lstrip('#').strip()
                if not titulo.startswith('Lista') and not titulo.startswith('Linhas'):
                    concelho = titulo
                continue
            zonas.append((linha, concelho or linha))
    return zonas


def link(nome):
    return (f'                    <li><a href="abertura-portas-{criar_slug(nome)}.html" '
            f'title="Abertura de portas {escape(em(nome))}">{escape(nome)}</a></li>')


def gerar_paginas():
    if not os.path.exists('zonas.html'):
        print("Erro: Não encontrei o ficheiro 'zonas.html' nesta pasta.")
        return
    if not os.path.exists('cidades.txt'):
        print("Erro: Não encontrei o ficheiro 'cidades.txt' nesta pasta.")
        return

    with open('zonas.html', 'r', encoding='utf-8') as f:
        modelo = f.read()

    zonas = ler_cidades()
    por_concelho = {}
    for nome, concelho in zonas:
        por_concelho.setdefault(concelho, []).append(nome)
    existentes = {nome for nome, _ in zonas}

    gerados = []
    for nome, concelho in zonas:
        slug = criar_slug(nome)
        irmas = por_concelho[concelho]
        sede = SEDE.get(concelho, concelho)
        e_sede = nome == sede or nome == concelho or concelho == "Regiões" or len(irmas) == 1
        n = sum(ord(c) for c in slug)  # escolhe a variante de texto de forma fixa por zona

        # Texto
        if nome in INTROS:
            paragrafos = INTROS[nome]
        elif concelho == "Regiões":
            paragrafos = [
                f"Fazemos abertura de portas 24 horas {em(nome)}, incluindo Braga, Guimarães, "
                "Vila Nova de Famalicão, Barcelos e Esposende.",
                SEGUNDO_PARAGRAFO[n % 3],
            ]
        elif e_sede:
            exemplos = [z for z in irmas if z not in (nome, sede, concelho)][:6]
            frase = f"Fazemos abertura de portas 24 horas {em(nome)}"
            if exemplos:
                frase += f" e em todas as freguesias do concelho, como {', '.join(exemplos[:-1])} e {exemplos[-1]}." \
                    if len(exemplos) > 1 else f" e em {exemplos[0]}."
            else:
                frase += ", a qualquer hora do dia ou da noite, também ao fim de semana e feriados."
            paragrafos = [frase, SEGUNDO_PARAGRAFO[n % 3]]
        else:
            ctx = {"em_cidade": em(nome), "Em_cidade": em(nome)[0].upper() + em(nome)[1:],
                   "de_concelho": de(concelho)}
            paragrafos = [VARIANTES_FREGUESIA[n % 3].format(**ctx), SEGUNDO_PARAGRAFO[(n // 3) % 3]]
        intro_html = "\n".join(f'            <p class="zone-intro-text">{escape(p)}</p>' for p in paragrafos)

        # Zonas vizinhas: sede do concelho + outras freguesias (a começar a seguir a esta) + concelhos vizinhos
        vizinhas = []
        if not e_sede and sede in existentes:
            vizinhas.append(sede)
        outras = [z for z in irmas if z != nome and z != sede]
        if outras:
            i = irmas.index(nome) if nome in irmas else 0
            rodadas = [z for z in irmas[i + 1:] + irmas[:i] if z in outras]
            vizinhas += rodadas[:10]
        if e_sede or len(vizinhas) < 4:
            vizinhas += [SEDE.get(c, c) for c in VIZINHOS.get(concelho, [])]
        vizinhas = [v for v in dict.fromkeys(vizinhas) if v in existentes and v != nome]
        vizinhas_html = "\n".join(link(v) for v in vizinhas)

        descricao = (f"Abertura de portas 24 horas {em(nome)}. Troca de fechaduras, portas blindadas, "
                     f"duplicação de chaves e comandos. 25 anos de experiência. Ligue 938 283 498.")

        pagina = (modelo
                  .replace("{intro_html}", intro_html)
                  .replace("{vizinhas_html}", vizinhas_html)
                  .replace("{descricao}", escape(descricao))
                  .replace("{em_cidade}", escape(em(nome)))
                  .replace("{de_cidade}", escape(de(nome)))
                  .replace("{slug}", slug)
                  .replace("{cidade}", escape(nome)))

        nome_arquivo = f"abertura-portas-{slug}.html"
        with open(nome_arquivo, 'w', encoding='utf-8') as out:
            out.write(pagina)
        gerados.append(nome_arquivo)

    print(f"OK: {len(gerados)} páginas de zona criadas/atualizadas")
    gerar_sitemap(gerados)


def gerar_sitemap(paginas_zona):
    hoje = date.today().isoformat()
    urls = [(f"{SITE}/", "1.00"),
            (f"{SITE}/zonas/zonas_de_abertura.html", "0.80"),
            (f"{SITE}/privacidade/", "0.30")]
    urls += [(f"{SITE}/zonas/{p}", "0.64") for p in paginas_zona]
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, prioridade in urls:
        linhas.append(f"<url>\n<loc>{loc}</loc>\n<lastmod>{hoje}</lastmod>\n<priority>{prioridade}</priority>\n</url>")
    linhas.append('</urlset>\n')
    with open(os.path.join('..', 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write("\n".join(linhas))
    print(f"OK: sitemap.xml atualizado com {len(urls)} páginas")


if __name__ == "__main__":
    gerar_paginas()
