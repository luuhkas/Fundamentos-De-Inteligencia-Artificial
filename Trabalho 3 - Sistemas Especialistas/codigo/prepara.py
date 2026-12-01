# Le os arquivos baixados do Wikidata (dados/wikidata) e monta as duas planilhas
# que alimentam os sistemas: dados/famosos.csv e dados/filmes.csv.
# Cada linha guarda o identificador do Wikidata, que e a fonte daquela informacao.
import csv, json, re
from collections import Counter

PASTA = "../dados/wikidata/"
campo = lambda r, k: r.get(k, {}).get("value", "")
carrega = lambda nome: json.load(open(PASTA + nome + ".json"))["results"]["bindings"]
rotulos = json.load(open(PASTA + "rotulos.json"))


def sem_parenteses(titulo):
    return re.sub(r"\s*\([^)]*\)$", "", titulo)


def nome_de(q):
    # o titulo do artigo da Wikipedia em portugues e o nome mais usado no Brasil
    r = rotulos.get(q, {})
    return sem_parenteses(r.get("ptwiki", "")) or r.get("ptbr") or r.get("pt") or r.get("mul") or r.get("en") or ""


def primeiro(texto, tabela, padrao=""):
    # devolve a categoria do primeiro valor do Wikidata que estiver na tabela
    for parte in texto.split("|"):
        for chave, categoria in tabela:
            if chave in parte.lower(): return categoria
    return padrao


def todos(texto, tabela):
    achados = []
    for chave, categoria in tabela:
        if any(chave in parte.lower() for parte in texto.split("|")) and categoria not in achados:
            achados.append(categoria)
    return achados


# ---------------------------------------------------------------- famosos
CABELO = [("ruivo", "ruivo"), ("rútilo", "ruivo"), ("loiro", "loiro"), ("castanho", "castanho"), ("preto", "preto"),
          ("grisalho", "grisalho ou branco"), ("cinza", "grisalho ou branco"), ("branco", "grisalho ou branco"),
          ("verde", "colorido"), ("azul", "colorido"), ("turquesa", "colorido"), ("rosa", "colorido"),
          ("roxo", "colorido"), ("bordô", "colorido"), ("careca", "careca"), ("calv", "careca")]
OLHOS = [("azul", "azuis"), ("celeste", "azuis"), ("verde", "verdes"), ("castanho", "castanhos"), ("avelã", "castanhos"),
         ("preto", "pretos"), ("vermelho", "vermelhos"), ("cinza", "cinza"), ("amarelo", "amarelos"), ("âmbar", "amarelos")]
AREA = [("futebol", "atleta"), ("tenista", "atleta"), ("basquet", "atleta"), ("lutador", "atleta"), ("pugilista", "atleta"),
        ("atleta", "atleta"), ("nadador", "atleta"), ("voleibol", "atleta"), ("ginasta", "atleta"), ("wrestl", "atleta"),
        ("cantor", "cantor ou músico"), ("músico", "cantor ou músico"), ("rapper", "cantor ou músico"),
        ("guitarrista", "cantor ou músico"), ("saxofonista", "cantor ou músico"), ("trompetista", "cantor ou músico"),
        ("ator", "ator ou atriz"), ("atriz", "ator ou atriz"),
        ("modelo", "modelo"), ("escritor", "escritor"), ("romancista", "escritor"),
        ("apresentador", "apresentador ou humorista"), ("humorista", "apresentador ou humorista"),
        ("comediante", "apresentador ou humorista"), ("youtuber", "apresentador ou humorista"),
        ("aristocrata", "realeza"), ("príncipe", "realeza"), ("princesa", "realeza"), ("consorte", "realeza")]
MIDIA = [("banda desenhada", "quadrinhos"), ("quadrinhos", "quadrinhos"), ("anime", "anime e mangá"), ("mangá", "anime e mangá"),
         ("jogo", "games"), ("animad", "desenho animado"), ("animação", "desenho animado"), ("literár", "livros"),
         ("livro", "livros"), ("filme", "cinema e TV"), ("cinema", "cinema e TV"), ("televis", "cinema e TV")]
REGIAO = {"Estados Unidos": "América do Norte", "Canadá": "América do Norte", "Brasil": "América do Sul",
          "Colômbia": "América do Sul", "Argentina": "América do Sul", "México": "América do Norte",
          "Reino Unido": "Europa", "França": "Europa", "Alemanha": "Europa", "Itália": "Europa", "Espanha": "Europa",
          "Suécia": "Europa", "Noruega": "Europa", "Países Baixos": "Europa", "Bélgica": "Europa", "Áustria": "Europa",
          "Rússia": "Europa", "Irlanda": "Europa", "Albânia": "Europa", "Turquia": "Europa", "Portugal": "Europa",
          "Dinamarca": "Europa", "Suíça": "Europa", "Polónia": "Europa", "Polônia": "Europa", "Ucrânia": "Europa",
          "Índia": "Ásia", "China": "Ásia", "Japão": "Ásia", "Coreia do Sul": "Ásia", "Israel": "Ásia", "Líbano": "Ásia",
          "Taiwan": "Ásia", "Filipinas": "Ásia", "Paquistão": "Ásia",
          "Nigéria": "África", "África do Sul": "África", "Quénia": "África", "Quênia": "África", "Benim": "África",
          "Etiópia": "África", "Angola": "África", "Egito": "África", "Somália": "África",
          "Austrália": "Oceania", "Nova Zelândia": "Oceania"}
FORA = ["pornogr", "político", "estadista", "terrorista", "militar", "criminoso", "nazi"]
UNIVERSO = [("terra-616", "Marvel"), ("marvel", "Marvel"), ("universo dc", "DC"), ("star wars", "Star Wars"),
            ("universo expandido", "Star Wars"), ("harry potter", "Harry Potter"), ("naruto", "Naruto"),
            ("simpsons", "Os Simpsons"), ("one piece", "One Piece"), ("dragon ball", "Dragon Ball"),
            ("mario", "Super Mario"), ("avatar", "Avatar: A Lenda de Aang"), ("resident evil", "Resident Evil"),
            ("pokémon", "Pokémon"), ("star trek", "Star Trek"), ("zelda", "The Legend of Zelda")]
NOMES_FORA = ["Bill Cosby", "Ezra Miller", "Comerciante Feliz", "Wikipe-tan", "Luce", "Kizuna AI", "Kasane Teto", "Li Wenliang"]


def geracao(ano):
    # a geracao e definida pela decada, porque a pergunta ao usuario e a decada de nascimento
    if ano < 1950: return "nascido até os anos 1940"
    if ano < 1970: return "nascido nos anos 1950 ou 1960"
    if ano < 1990: return "nascido nos anos 1970 ou 1980"
    return "nascido dos anos 1990 em diante"


def monta_famosos(max_reais=170, max_personagens=120):
    famosos, vistos = [], set()
    for r in carrega("pessoas"):
        q = campo(r, "p").split("/")[-1]
        nome, ocup, ano = nome_de(q), campo(r, "ocupacao"), campo(r, "nasc")[:4]
        if q in vistos or not nome or nome in NOMES_FORA or not ano.isdigit() or not 1900 <= int(ano) <= 2007: continue
        if nome.startswith("Q") and nome[1:].isdigit(): continue
        if any(x in ocup.lower() for x in FORA): continue
        sexo = {"masculino": "masculino", "feminino": "feminino"}.get(campo(r, "genero"))
        cabelo, olhos = primeiro(campo(r, "cabelo"), CABELO), primeiro(campo(r, "olhos"), OLHOS)
        areas = todos(ocup, AREA)
        pais = next((p for p in campo(r, "pais").split("|") if p in REGIAO), "")
        if not (sexo and cabelo and olhos and areas and pais): continue
        vistos.add(q)
        famosos.append(dict(wikidata=q, nome=nome, tipo="pessoa real", sexo=sexo, cabelo=cabelo, olhos=olhos,
                            area="|".join(areas[:2]), midia="", universo="", pais=pais, regiao=REGIAO[pais], nascimento=ano,
                            geracao=geracao(int(ano)), obras=campo(r, "obras"), popularidade=campo(r, "sl")))
    brasil = [f for f in famosos if f["pais"] == "Brasil"][:25]
    famosos = [f for f in famosos if f["pais"] != "Brasil"][:max_reais - len(brasil)] + brasil
    personagens = []
    for r in carrega("pers"):
        q = campo(r, "p").split("/")[-1]
        nome = nome_de(q)
        sexo = {"masculino": "masculino", "feminino": "feminino"}.get(campo(r, "genero"))
        cabelo = primeiro(campo(r, "cabelo"), CABELO)
        midias = todos(campo(r, "tipo"), MIDIA)
        if q in vistos or not nome or nome in NOMES_FORA or not (sexo and cabelo and midias): continue
        if nome.startswith("Q") and nome[1:].isdigit(): continue
        vistos.add(q)
        # a cor dos olhos so esta registrada para uma parte dos personagens, entao nao e usada neles
        obras = campo(r, "universo") or campo(r, "obras")
        universo = primeiro(campo(r, "universo") + "|" + campo(r, "obras"), UNIVERSO, "outro universo")
        personagens.append(dict(wikidata=q, nome=nome, tipo="personagem fictício", sexo=sexo, cabelo=cabelo, olhos="",
                                area="", midia="|".join(midias[:2]), universo=universo, pais="", regiao="", nascimento="",
                                geracao="", obras=obras, popularidade=campo(r, "sl")))
    return famosos + personagens[:max_personagens]


# ---------------------------------------------------------------- filmes
GENERO = [("filme de animação", "animação"), ("anime", "animação"), ("terror", "terror"), ("horror", "terror"),
          ("ficção científica", "ficção científica"), ("fantasia", "fantasia"), ("super-herói", "super-herói"),
          ("guerra", "guerra"), ("faroeste", "faroeste"), ("western", "faroeste"), ("musical", "musical"),
          ("comédia", "comédia"), ("sitcom", "comédia"), ("humor", "comédia"),
          ("romance", "romance"), ("romântic", "romance"),
          ("crime", "policial e crime"), ("policial", "policial e crime"), ("gângster", "policial e crime"),
          ("criminal", "policial e crime"), ("noir", "policial e crime"),
          ("suspense", "suspense"), ("thriller", "suspense"), ("mistério", "suspense"),
          ("ação", "ação"), ("aventura", "aventura"), ("document", "documentário"),
          ("cinebiografia", "biografia"), ("biográfic", "biografia"), ("drama", "drama"),
          ("infantil", "infantil"), ("familiar", "infantil"), ("médica", "drama"), ("soap opera", "drama"),
          ("telenovela", "drama")]
# titulos que a extracao automatica nao achou ou pegou errado, corrigidos na mao
TITULOS = {"The Godfather": "O Poderoso Chefão", "Gone with the Wind": "E o Vento Levou",
           "Harry Potter and the Chamber of Secrets": "Harry Potter e a Câmara Secreta",
           "Harry Potter and the Order of the Phoenix": "Harry Potter e a Ordem da Fênix",
           "Harry Potter and the Half-Blood Prince": "Harry Potter e o Enigma do Príncipe",
           "The Hobbit: An Unexpected Journey": "O Hobbit: Uma Jornada Inesperada",
           "Criminal Minds e Mentes Criminosas": "Criminal Minds", "VIVER A VIDA": "Viver a Vida"}
TITULOS_FORA = ["El clon", "Babylonian", "Bad Cat"]
PAISES = ["Brasil", "Estados Unidos", "Reino Unido", "Japão", "França", "Itália", "Coreia do Sul", "Alemanha", "Espanha"]


def titulo_brasileiro(q):
    # o artigo da Wikipedia em portugues costuma trazer "(bra: Titulo no Brasil; prt: Titulo em Portugal)"
    intro = rotulos.get(q, {}).get("intro", "")
    m = re.search(r"\((?:[^()]*?)\b(?:bra|BRA|BR|Br|br|no Brasil|Brasil)\b(?:/(?:pt|prt|Prt|PT))?\.?:?\s*([^;,/()\n]{2,110})", intro)
    if m:
        t = m.group(1).split(" ou ")[0].strip(" .\"'")
        if t.startswith("como "): t = t[5:]
        if t and not t.lower().startswith(("e ", "prt", "pt", "asileir")): return t
    r = rotulos.get(q, {})
    return r.get("ptbr") or sem_parenteses(r.get("ptwiki", "")) or r.get("pt") or r.get("mul") or r.get("en") or ""


def epoca(ano):
    if ano < 1980: return "clássico (até 1979)"
    if ano < 2000: return "anos 80 e 90"
    if ano < 2010: return "anos 2000"
    return "de 2010 em diante"


def duracao(minutos):
    if minutos <= 100: return "curta (até 100 min)"
    if minutos <= 140: return "média (101 a 140 min)"
    return "longa (mais de 140 min)"


def monta_filmes():
    elenco = json.load(open(PASTA + "elenco.json"))     # atores na ordem em que aparecem no Wikidata
    filmes, vistos = [], set()
    # as novelas vem antes das series porque tambem aparecem na consulta de series brasileiras
    for arquivo, tipo in [("filmes", "filme"), ("animacoes", "filme"), ("filmesbr", "filme"), ("novelas", "novela"),
                          ("series", "série"), ("seriesbr", "série")]:
        for r in carrega(arquivo):
            q = campo(r, "f").split("/")[-1]
            generos_wd, ano = campo(r, "genero"), campo(r, "ano")
            if q in vistos or "pornogr" in generos_wd or not ano: continue
            if arquivo == "seriesbr" and int(campo(r, "sl")) < 9: continue
            titulo, generos = titulo_brasileiro(q), todos(generos_wd, GENERO)
            titulo = TITULOS.get(titulo, titulo)
            if titulo in TITULOS_FORA or titulo.startswith("com o sub"): continue
            paises = campo(r, "pais").split("|")
            nacional = arquivo in ("filmesbr", "seriesbr", "novelas")
            pais = "Brasil" if nacional else next((p for p in paises if p in PAISES and p != "Brasil"), "outro país")
            if arquivo == "animacoes" and "animação" not in generos: generos.insert(0, "animação")
            if not titulo or not generos: continue
            if titulo.startswith("Q") and titulo[1:].isdigit(): continue
            este_tipo = tipo
            if este_tipo == "filme":
                if not campo(r, "duracao"): continue
                dur = duracao(float(campo(r, "duracao")))
            else:
                dur = "em episódios"
            atores = elenco.get(q, {}).get("atores", [])[:4]
            diretores = elenco.get(q, {}).get("diretores", []) or campo(r, "diretor").split("|")
            vistos.add(q)
            filmes.append(dict(wikidata=q, titulo=titulo, tipo=este_tipo, ano=ano, decada=ano[:3] + "0", epoca=epoca(int(ano)),
                               minutos=campo(r, "duracao").split(".")[0] if este_tipo == "filme" else "", duracao=dur,
                               generos="|".join(generos[:3]), pais=pais,
                               origem="nacional" if pais == "Brasil" else "internacional",
                               estilo="animação" if "animação" in generos else "com atores",
                               oscar="Sim" if campo(r, "oscarmf") != "0" else "Não",
                               franquia="Sim" if campo(r, "franquia") != "0" else "Não",
                               adaptacao="Sim" if campo(r, "baseado") != "0" else "Não",
                               diretor=diretores[0], atores="|".join(atores),
                               popularidade=campo(r, "sl")))
    return filmes


if __name__ == "__main__":
    famosos = monta_famosos()
    with open("../dados/famosos.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(famosos[0])); w.writeheader(); w.writerows(famosos)
    print(len(famosos), "famosos", Counter(x["tipo"] for x in famosos))
    for k in ["sexo", "cabelo", "olhos", "regiao", "geracao"]: print(k, Counter(x[k] for x in famosos).most_common())
    print(Counter(a for x in famosos for a in (x["area"] + "|" + x["midia"]).split("|") if a).most_common())

    filmes = monta_filmes()
    with open("../dados/filmes.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filmes[0])); w.writeheader(); w.writerows(filmes)
    print(len(filmes), "filmes", Counter(x["tipo"] for x in filmes), Counter(x["origem"] for x in filmes))
    for k in ["epoca", "duracao", "pais", "oscar", "franquia", "adaptacao", "estilo"]: print(k, Counter(x[k] for x in filmes).most_common())
    print(Counter(g for x in filmes for g in x["generos"].split("|")).most_common())
