# Monta os dois sistemas especialistas a partir das planilhas e grava os .BCM
# que o Expert SINTA abre: bases/famosos.bcm e bases/filmes.bcm
import csv
from collections import Counter
from base import Base
from id3 import monta_arvore, caminhos, ganho

AUTORES = "Lucas Silva Maués e Pedro Cangussu Fernandes Sales"
CNF_PARECIDO = 30        # confianca que cada nivel de respostas iguais da a um item parecido
MAX_PARECIDOS = 10       # quantos itens entram numa regra de parecidos
NAO_USA = "não se aplica"


def le(caminho):
    return list(csv.DictReader(open(caminho, newline="")))


def valores_de(linhas, coluna):
    return sorted(set(l[coluna] for l in linhas if l[coluna] and l[coluna] != NAO_USA))


# a primeira pergunta (o tipo) e fixa, porque as outras dependem dela: cor dos olhos e pais
# so fazem sentido para pessoa real, duracao em minutos so para filme, e assim por diante.
# Dentro de cada tipo a ordem das perguntas e a do ID3.
def arvore_por_tipo(linhas, atributos_do_tipo, escolhe):
    filhos = {}
    for tipo, atributos in atributos_do_tipo.items():
        grupo = [l for l in linhas if l["tipo"] == tipo]
        if grupo: filhos[tipo] = monta_arvore(grupo, atributos, escolhe)
    return {"atributo": "tipo", "itens": sorted(set(l["item"] for l in linhas)), "filhos": filhos}


# transforma a arvore do ID3 em regras:
#  - cada folha vira uma regra com CNF 100 (bateu com todas as respostas)
#  - cada no interno vira uma regra de "parecidos" com CNF menor (bateu so com o comeco das respostas).
#    Se o grupo do no for grande, entram so os mais conhecidos dele.
# Um item que bate com varios niveis recebe a regra de parecidos de cada nivel, e o Sinta
# junta os CNFs (c1 + c2 - c1 x c2), entao quem bate com mais respostas fica com CNF maior.
def regras_da_arvore(base, arvore, nomes_variaveis, objetivo, busca, popularidade):
    folhas = parecidos = 0
    for caminho, no in caminhos(arvore):
        premissas = [("forma de busca", busca)] + [(nomes_variaveis[a], v) for a, v in caminho]
        resumo = ", ".join(v for _, v in caminho)
        if "filhos" not in no:
            folhas += 1
            base.regra(resumo, premissas, [(objetivo, item, 100) for item in no["itens"]])
        elif len(caminho) >= 2:         # so o tipo e pouco para dizer que e parecido
            parecidos += 1
            itens = sorted(no["itens"], key=lambda i: -popularidade[i])[:MAX_PARECIDOS]
            base.regra("parecidos: " + resumo, premissas, [(objetivo, item, CNF_PARECIDO) for item in sorted(itens)])
    return folhas, parecidos


def regras_de_grupo(base, variavel_perguntada, variavel_concluida, grupos):
    # exemplo: pais = Franca OU pais = Italia ... ENTAO regiao = Europa
    for grupo, membros in grupos.items():
        base.regra(variavel_concluida + ": " + grupo, [(variavel_perguntada, m) for m in membros],
                   [(variavel_concluida, grupo, 100)], ou=True)


# ---------------------------------------------------------------- famosos
ATRIBUTOS_FAMOSOS = {"tipo": "tipo de famoso", "sexo": "sexo", "cabelo": "cor do cabelo", "olhos": "cor dos olhos",
                     "area": "área de atuação", "regiao": "região de origem", "geracao": "geração",
                     "midia": "mídia de origem", "universo": "universo do personagem"}
TIPOS_FAMOSOS = {"pessoa real": ["sexo", "cabelo", "olhos", "area", "regiao", "geracao"],
                 "personagem fictício": ["sexo", "cabelo", "midia", "universo"]}


def linhas_famosos(famosos):
    # quem tem duas areas (ou duas midias) entra uma vez em cada, para ser achado pelas duas
    linhas = []
    for f in famosos:
        for area in (f["area"] or NAO_USA).split("|"):
            for midia in (f["midia"] or NAO_USA).split("|"):
                l = dict(f, item=f["rotulo"], area=area, midia=midia)
                for coluna in ["olhos", "regiao", "geracao", "universo"]: l[coluna] = l[coluna] or NAO_USA
                linhas.append(l)
    return linhas


def obras_dos_famosos(famosos, filmes):
    # obra -> famosos ligados a ela. Para pessoa real: as obras notaveis do Wikidata e os filmes
    # da nossa base em que ela esta no elenco (no maximo 2 por pessoa, para o menu nao ficar enorme).
    # Para personagem: o universo dele (Star Wars, Marvel...) ou, se nao tiver, a primeira obra.
    elenco = {}
    for filme in filmes:
        for ator in filme["atores"].split("|"):
            elenco.setdefault(ator, []).append(filme["titulo"])
    obras = {}
    for f in famosos:
        proprias = [o for o in f["obras"].split("|") if o]
        if f["tipo"] == "pessoa real":
            escolhidas = (proprias + [t for t in elenco.get(f["nome"], []) if t not in proprias])[:2]
        elif f["universo"] != "outro universo":
            escolhidas = [f["universo"]]
        else:
            escolhidas = proprias[:1]
        f["obras_usadas"] = escolhidas
        for o in escolhidas: obras.setdefault(o, []).append(f["rotulo"])
    return {o: sorted(p) for o, p in sorted(obras.items())}


def base_famosos(famosos, filmes, escolhe=ganho):
    for f in famosos: f["rotulo"] = f["nome"]
    obras = obras_dos_famosos(famosos, filmes)
    for f in famosos:   # o valor mostrado no resultado ja traz as obras
        mostra = [o for o in f["obras_usadas"] if o != f["nome"]]
        if mostra: f["rotulo"] = f["nome"] + " (" + ", ".join(mostra) + ")"
    obras = obras_dos_famosos(famosos, filmes)
    linhas = linhas_famosos(famosos)
    b = Base("Quem é o famoso?", AUTORES,
             ["Este sistema recomenda pessoas famosas e personagens a partir",
              "das características físicas (sexo, cor do cabelo e dos olhos),",
              "da área em que atuam, da origem e das obras em que trabalharam.",
              "", "Os dados vieram do Wikidata. A ordem das perguntas foi definida",
              "por uma árvore de decisão montada com o algoritmo ID3."])
    b.variavel("forma de busca", ["pelas características", "por uma obra"],
               pergunta="Como você quer procurar o famoso?",
               motivo=["Dá pra descrever a pessoa ou escolher uma obra em que ela trabalhou."])
    b.variavel("tipo de famoso", valores_de(linhas, "tipo"), pergunta="É uma pessoa real ou um personagem?")
    b.variavel("sexo", valores_de(linhas, "sexo"), pergunta="Qual o sexo?")
    b.variavel("cor do cabelo", valores_de(linhas, "cabelo"), pergunta="Qual a cor do cabelo?")
    b.variavel("cor dos olhos", valores_de(linhas, "olhos"), pergunta="Qual a cor dos olhos?")
    b.variavel("área de atuação", valores_de(linhas, "area"), pergunta="Em que área a pessoa atua?")
    b.variavel("mídia de origem", valores_de(linhas, "midia"), pergunta="De que tipo de mídia é o personagem?")
    b.variavel("universo do personagem", valores_de(linhas, "universo"), pergunta="De qual universo é o personagem?")
    paises = valores_de(famosos, "pais")
    b.variavel("país de origem", paises, pergunta="De que país a pessoa é?",
               motivo=["O país é usado para descobrir a região de origem."])
    b.variavel("região de origem", valores_de(linhas, "regiao"))
    decadas = sorted(set(f["nascimento"][:3] + "0" for f in famosos if f["nascimento"]))
    b.variavel("década de nascimento", ["anos " + d for d in decadas], pergunta="Em que década a pessoa nasceu?",
               motivo=["A década é usada para descobrir a geração."])
    b.variavel("geração", valores_de(linhas, "geracao"))
    b.variavel("obra", list(obras), pergunta="Qual é a obra?")
    b.variavel("famoso recomendado", sorted(set(f["rotulo"] for f in famosos)), multi=True)
    b.objetivo("famoso recomendado")

    regioes = {}
    for f in famosos:
        if f["pais"] and f["pais"] not in regioes.setdefault(f["regiao"], []): regioes[f["regiao"]].append(f["pais"])
    regras_de_grupo(b, "país de origem", "região de origem", {r: sorted(p) for r, p in sorted(regioes.items())})
    geracoes = {}
    for f in famosos:
        d = "anos " + f["nascimento"][:3] + "0"
        if f["nascimento"] and d not in geracoes.setdefault(f["geracao"], []): geracoes[f["geracao"]].append(d)
    geracoes = {g: sorted(d) for g, d in sorted(geracoes.items())}
    regras_de_grupo(b, "década de nascimento", "geração", geracoes)

    arvore = arvore_por_tipo(linhas, TIPOS_FAMOSOS, escolhe)
    popularidade = {f["rotulo"]: int(f["popularidade"]) for f in famosos}
    folhas, parecidos = regras_da_arvore(b, arvore, ATRIBUTOS_FAMOSOS, "famoso recomendado", "pelas características",
                                         popularidade)
    for obra, pessoas in obras.items():
        b.regra("obra: " + obra, [("forma de busca", "por uma obra"), ("obra", obra)],
                [("famoso recomendado", p, 100) for p in pessoas])
    return b, arvore, linhas, dict(folhas=folhas, parecidos=parecidos, obras=len(obras))


# ---------------------------------------------------------------- filmes
ATRIBUTOS_FILMES = {"tipo": "tipo de obra", "origem": "origem", "genero": "gênero", "epoca": "época",
                    "duracao": "duração", "estilo": "estilo", "oscar": "ganhou o Oscar de melhor filme",
                    "franquia": "faz parte de uma franquia", "adaptacao": "é adaptação de outra obra"}
TIPOS_FILMES = {"filme": ["origem", "genero", "epoca", "duracao", "estilo", "oscar", "franquia", "adaptacao"],
                "série": ["origem", "genero", "epoca", "estilo", "franquia", "adaptacao"],
                "novela": ["genero", "epoca"]}


def linhas_filmes(filmes):
    linhas = []
    for f in filmes:
        generos = [g for g in f["generos"].split("|") if g != "animação"] or ["infantil"]
        for g in generos:
            linhas.append(dict(f, item=f["rotulo"], genero=g))
    return linhas


def mais_frequentes(filmes, coluna, minimo, maximo):
    conta = Counter(n for f in filmes for n in f[coluna].split("|") if n)
    return sorted(n for n, k in conta.most_common(maximo) if k >= minimo)


def base_filmes(filmes, escolhe=ganho):
    for f in filmes:
        f["rotulo"] = f"{f['titulo']} ({f['ano']})"
    repetidos = [r for r, n in Counter(f["rotulo"] for f in filmes).items() if n > 1]
    for f in filmes:
        if f["rotulo"] in repetidos: f["rotulo"] = f"{f['titulo']} ({f['tipo']}, {f['ano']})"
    linhas = linhas_filmes(filmes)
    atores = mais_frequentes(filmes, "atores", 2, 60)
    diretores = mais_frequentes(filmes, "diretor", 2, 40)
    b = Base("O que assistir?", AUTORES,
             ["Este sistema recomenda filmes, séries e novelas a partir do",
              "gênero, da época, da duração, da origem e de outras",
              "características. Também dá pra procurar por ator ou por diretor.",
              "", "Os dados vieram do Wikidata. A ordem das perguntas foi definida",
              "por uma árvore de decisão montada com o algoritmo ID3."])
    b.variavel("forma de busca", ["pelas características", "por ator ou atriz", "por diretor"],
               pergunta="Como você quer escolher o que assistir?")
    b.variavel("tipo de obra", valores_de(linhas, "tipo"), pergunta="Você quer um filme, uma série ou uma novela?")
    paises = valores_de(filmes, "pais")
    b.variavel("país de produção", paises, pergunta="De que país você quer a produção?",
               motivo=["O país é usado para saber se a produção é nacional ou internacional."])
    b.variavel("origem", ["nacional", "internacional"])
    decadas = ["anos " + d for d in valores_de(filmes, "decada")]
    b.variavel("década de lançamento", decadas, pergunta="De que década você quer?",
               motivo=["A década é usada para descobrir a época."])
    b.variavel("época", valores_de(linhas, "epoca"))
    b.variavel("gênero", valores_de(linhas, "genero"), pergunta="Qual gênero você quer assistir?")
    b.variavel("duração", [d for d in valores_de(linhas, "duracao") if d != "em episódios"], pergunta="Quanto tempo de duração?")
    b.variavel("estilo", valores_de(linhas, "estilo"), pergunta="Você prefere animação ou produção com atores?")
    b.variavel("ganhou o Oscar de melhor filme", [], pergunta="Você quer um ganhador do Oscar de melhor filme?")
    b.variavel("faz parte de uma franquia", [], pergunta="Pode fazer parte de uma franquia (ter continuações)?")
    b.variavel("é adaptação de outra obra", [], pergunta="Você quer uma adaptação de livro, quadrinho ou outra obra?")
    b.variavel("ator ou atriz", atores, pergunta="Com qual ator ou atriz?")
    b.variavel("diretor", diretores, pergunta="De qual diretor?")
    b.variavel("recomendação", sorted(set(f["rotulo"] for f in filmes)), multi=True)
    b.objetivo("recomendação")

    regras_de_grupo(b, "país de produção", "origem",
                    {"nacional": ["Brasil"], "internacional": [p for p in paises if p != "Brasil"]})
    epocas = {}
    for f in filmes:
        d = "anos " + f["decada"]
        if d not in epocas.setdefault(f["epoca"], []): epocas[f["epoca"]].append(d)
    regras_de_grupo(b, "década de lançamento", "época", {e: sorted(d) for e, d in sorted(epocas.items())})

    arvore = arvore_por_tipo(linhas, TIPOS_FILMES, escolhe)
    popularidade = {f["rotulo"]: int(f["popularidade"]) for f in filmes}
    folhas, parecidos = regras_da_arvore(b, arvore, ATRIBUTOS_FILMES, "recomendação", "pelas características", popularidade)
    for ator in atores:
        b.regra("ator: " + ator, [("forma de busca", "por ator ou atriz"), ("ator ou atriz", ator)],
                [("recomendação", f["rotulo"], 100) for f in filmes if ator in f["atores"].split("|")])
    for diretor in diretores:
        b.regra("diretor: " + diretor, [("forma de busca", "por diretor"), ("diretor", diretor)],
                [("recomendação", f["rotulo"], 100) for f in filmes if f["diretor"] == diretor])
    return b, arvore, linhas, dict(folhas=folhas, parecidos=parecidos, atores=len(atores), diretores=len(diretores))


if __name__ == "__main__":
    filmes, famosos = le("../dados/filmes.csv"), le("../dados/famosos.csv")
    b1, _, _, n1 = base_famosos(famosos, filmes)
    b1.grava("../bases/famosos.bcm")
    print("famosos:", len(b1.b["regras"]), "regras", n1, len(b1.b["variaveis"]), "variaveis", len(b1.b["valores"]), "valores")
    b2, _, _, n2 = base_filmes(filmes)
    b2.grava("../bases/filmes.bcm")
    print("filmes:", len(b2.b["regras"]), "regras", n2, len(b2.b["variaveis"]), "variaveis", len(b2.b["valores"]), "valores")
