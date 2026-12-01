# ID3 (Quinlan, 1986): escolhe a cada passo o atributo de maior ganho de informacao.
# Aqui cada item (um famoso ou um filme) e a sua propria classe, entao a entropia
# de um conjunto mede quanta duvida ainda existe sobre qual item o usuario quer.
from math import log2
from collections import Counter


def entropia(linhas):
    total = len(linhas)
    conta = Counter(l["item"] for l in linhas)
    return -sum(n / total * log2(n / total) for n in conta.values())


def separa(linhas, atributo):
    grupos = {}
    for l in linhas:
        grupos.setdefault(l[atributo], []).append(l)
    return grupos


def ganho(linhas, atributo):
    depois = 0
    for grupo in separa(linhas, atributo).values():
        depois += len(grupo) / len(linhas) * entropia(grupo)
    return entropia(linhas) - depois


# devolve a arvore como dicionario:
def monta_arvore(linhas, atributos, escolhe=ganho):
    # "escolhe" e o criterio de escolha do atributo. O padrao e o ganho de informacao (ID3);
    # os outros criterios so existem para a comparacao do confere.py
    itens = sorted(set(l["item"] for l in linhas))
    uteis = [a for a in atributos if ganho(linhas, a) > 1e-9]     # atributos que ainda separam alguma coisa
    if len(itens) == 1 or not uteis:
        return {"itens": itens}
    melhor = max(uteis, key=lambda a: escolhe(linhas, a))
    resto = [a for a in atributos if a != melhor]
    filhos = {}
    for valor, grupo in sorted(separa(linhas, melhor).items()):
        filhos[valor] = monta_arvore(grupo, resto, escolhe)
    return {"atributo": melhor, "itens": itens, "filhos": filhos}


# percorre a arvore e devolve os caminhos: (lista de (atributo, valor), no)
def caminhos(arvore, prefixo=()):
    saida = [(list(prefixo), arvore)]
    for valor, filho in arvore.get("filhos", {}).items():
        saida += caminhos(filho, prefixo + ((arvore["atributo"], valor),))
    return saida
