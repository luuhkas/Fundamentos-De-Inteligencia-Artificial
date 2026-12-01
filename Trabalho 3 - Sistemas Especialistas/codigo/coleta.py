# Baixa os dados do Wikidata (https://query.wikidata.org) e salva em dados/wikidata.
# So precisa rodar de novo se quiser atualizar a base: os arquivos baixados em
# 01/12/2026 ja estao na pasta. O Wikidata limita a quantidade de chamadas,
# por isso tem uma pausa entre elas.
import json, sys, time, urllib.parse, urllib.request

PASTA = "../dados/wikidata/"
SAIDA = sys.argv[1] if len(sys.argv) > 1 else PASTA     # pasta onde salvar (padrao: a mesma)
AGENTE = {"User-Agent": "trabalho-academico-sistemas-especialistas/1.0"}
campo = lambda r, k: r.get(k, {}).get("value", "")
NOMES = ["pessoas", "personagens", "filmes", "animacoes", "filmesbr", "series", "seriesbr", "novelas"]


def baixa(url, parametros):
    pedido = urllib.request.Request(url + "?" + urllib.parse.urlencode(parametros), headers=AGENTE)
    for tentativa in range(6):
        try:
            return json.load(urllib.request.urlopen(pedido, timeout=120))
        except Exception:
            time.sleep(8 * (tentativa + 1))
    return {}


def sparql(consulta):
    r = baixa("https://query.wikidata.org/sparql", {"query": consulta, "format": "json"})
    return r["results"]["bindings"]


def salva(nome, linhas):
    json.dump({"results": {"bindings": linhas}}, open(SAIDA + nome + ".json", "w"), ensure_ascii=False)


if __name__ == "__main__":
    # 1) as consultas principais (uma por arquivo da pasta consultas)
    dados = {}
    for nome in NOMES:
        dados[nome] = sparql(open(PASTA + "consultas/" + nome + ".rq").read())
        salva("pers" if nome == "personagens" else nome, dados[nome])
        print(nome, len(dados[nome]))
        time.sleep(2)

    # 2) elenco e diretores de cada obra. A consulta SPARQL nao guarda a ordem do elenco,
    #    entao os atores vem da pagina do item, que lista primeiro os papeis principais
    obras = []
    for nome in NOMES[2:]:
        for r in dados[nome]:
            q = campo(r, "f").split("/")[-1]
            if q not in obras: obras.append(q)
    ordem = {}
    for i in range(0, len(obras), 50):
        r = baixa("https://www.wikidata.org/w/api.php", dict(action="wbgetentities", format="json", props="claims",
                  ids="|".join(obras[i:i + 50])))
        for q, e in r.get("entities", {}).items():
            c = e.get("claims", {})
            pega = lambda p: [x["mainsnak"]["datavalue"]["value"]["id"] for x in c.get(p, []) if x["mainsnak"].get("datavalue")]
            ordem[q] = dict(atores=(pega("P161") or pega("P725"))[:6], diretores=pega("P57")[:2])
        time.sleep(3)
    pessoas = sorted(set(x for v in ordem.values() for x in v["atores"] + v["diretores"]))
    nomes = {}
    for i in range(0, len(pessoas), 250):
        lote = " ".join("wd:" + q for q in pessoas[i:i + 250])
        for r in sparql("SELECT ?a (COALESCE(?pt, ?mul, ?en) AS ?nome) WHERE { VALUES ?a { %s } "
                        "OPTIONAL { ?a rdfs:label ?pt. FILTER(LANG(?pt)='pt') } "
                        "OPTIONAL { ?a rdfs:label ?mul. FILTER(LANG(?mul)='mul') } "
                        "OPTIONAL { ?a rdfs:label ?en. FILTER(LANG(?en)='en') } }" % lote):
            nomes[campo(r, "a").split("/")[-1]] = campo(r, "nome")
        time.sleep(2)
    elenco = {q: dict(atores=[nomes[a] for a in v["atores"] if nomes.get(a)],
                      diretores=[nomes[a] for a in v["diretores"] if nomes.get(a)]) for q, v in ordem.items()}
    json.dump(elenco, open(SAIDA + "elenco.json", "w"), ensure_ascii=False)

    # 3) nomes em portugues e o comeco do artigo da Wikipedia (de onde sai o titulo brasileiro)
    ids = sorted(set(obras) | set(campo(r, "p").split("/")[-1] for n in ["pessoas", "personagens"] for r in dados[n]))
    rotulos = {}
    for i in range(0, len(ids), 50):
        r = baixa("https://www.wikidata.org/w/api.php", dict(action="wbgetentities", format="json", props="labels|sitelinks",
                  languages="pt-br|pt|en|mul", sitefilter="ptwiki", ids="|".join(ids[i:i + 50])))
        for q, e in r.get("entities", {}).items():
            l = e.get("labels", {})
            rotulos[q] = dict(ptbr=l.get("pt-br", {}).get("value", ""), pt=l.get("pt", {}).get("value", ""),
                              en=l.get("en", {}).get("value", ""), mul=l.get("mul", {}).get("value", ""),
                              ptwiki=e.get("sitelinks", {}).get("ptwiki", {}).get("title", ""))
        time.sleep(2)
    artigo = {rotulos[q]["ptwiki"]: q for q in obras if rotulos.get(q, {}).get("ptwiki")}
    titulos = list(artigo)
    for i in range(0, len(titulos), 20):
        r = baixa("https://pt.wikipedia.org/w/api.php", dict(action="query", format="json", prop="extracts", exintro="1",
                  explaintext="1", exlimit="20", redirects="1", titles="|".join(titulos[i:i + 20])))
        consulta = r.get("query", {})
        veio_de = {x["to"]: x["from"] for x in consulta.get("redirects", [])}
        veio_de.update({x["to"]: veio_de.get(x["from"], x["from"]) for x in consulta.get("normalized", [])})
        for pagina in consulta.get("pages", {}).values():
            titulo = veio_de.get(pagina.get("title", ""), pagina.get("title", ""))
            if titulo in artigo: rotulos[artigo[titulo]]["intro"] = pagina.get("extract", "")[:400]
        time.sleep(2)
    json.dump(rotulos, open(SAIDA + "rotulos.json", "w"), ensure_ascii=False)
