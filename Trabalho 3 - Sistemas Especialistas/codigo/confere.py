# Testa as duas bases no simulador da maquina de inferencia:
#  1) todo item da planilha e recomendado com 100% quando as respostas sao as dele
#  2) quantas perguntas o sistema faz com a ordem do ID3 e com outras ordens
#  3) quantas consultas sorteadas terminam sem nenhuma recomendacao
import random
from base import DESCONHECIDO
from gera import le, base_famosos, base_filmes, ATRIBUTOS_FAMOSOS, ATRIBUTOS_FILMES
from id3 import ganho
from motor import consulta

# de qual pergunta sai cada variavel concluida por regra
ORIGEM_FAMOSOS = {"região de origem": ("país de origem", "pais", lambda l: l["pais"]),
                  "geração": ("década de nascimento", "nascimento", lambda l: "anos " + l["nascimento"][:3] + "0")}
ORIGEM_FILMES = {"origem": ("país de produção", "pais", lambda l: l["pais"]),
                 "época": ("década de lançamento", "decada", lambda l: "anos " + l["decada"])}


def respostas_de(base, linha, atributos, origem):
    r = {base.var["forma de busca"]: base.val[("forma de busca", "pelas características")]}
    for coluna, variavel in atributos.items():
        if variavel in origem:
            perguntada, coluna_bruta, valor = origem[variavel]
            if linha[coluna_bruta]: r[base.var[perguntada]] = base.val[(perguntada, valor(linha))]
        elif linha[coluna] not in ("", "não se aplica", "em episódios"):
            r[base.var[variavel]] = base.codigo_valor(variavel, linha[coluna])
    return r


def testa(nome, base, linhas, atributos, origem, objetivo):
    obj = base.var[objetivo]
    erros, perguntas = 0, []
    for l in linhas:
        m = consulta(base, respostas_de(base, l, atributos, origem), objetivo)
        cnf = m.memoria[obj].get(base.val[(objetivo, l["item"])], 0)
        if cnf < 0.999: erros += 1
        perguntas.append(len(m.perguntas) - 1)        # sem contar a forma de busca
    print(f"{nome}: {len(linhas)} consultas, {erros} erros, perguntas por consulta:",
          f"media {sum(perguntas) / len(perguntas):.2f}, minimo {min(perguntas)}, maximo {max(perguntas)}")
    return sum(perguntas) / len(perguntas)


def sem_resposta(nome, base, linhas, atributos, origem, objetivo, n=2000):
    # sorteia o tipo e depois cada resposta separadamente, entre os valores que existem naquele tipo
    random.seed(1)
    vazias = 0
    for _ in range(n):
        tipo = random.choice(linhas)["tipo"]
        do_tipo = [l for l in linhas if l["tipo"] == tipo]
        mistura = {c: random.choice(do_tipo)[c] for c in linhas[0]}
        mistura["item"] = ""
        m = consulta(base, respostas_de(base, mistura, atributos, origem), objetivo)
        if set(m.memoria[base.var[objetivo]]) == {DESCONHECIDO}: vazias += 1
    print(f"{nome}: {vazias} de {n} consultas sorteadas ficaram sem recomendacao ({100 * vazias / n:.1f}%)")


# monta a base escolhendo o atributo por outro criterio, para comparar com o ID3
def media_com_outra_ordem(montador, atributos, origem, objetivo, criterio):
    base, _, linhas, _ = montador(criterio)
    obj = base.var[objetivo]
    total = 0
    for l in linhas:
        m = consulta(base, respostas_de(base, l, atributos, origem), objetivo)
        assert m.memoria[obj].get(base.val[(objetivo, l["item"])], 0) > 0.999
        total += len(m.perguntas) - 1
    return total / len(linhas)


if __name__ == "__main__":
    filmes = le("../dados/filmes.csv")
    for nome, montador, atributos, origem, objetivo in [
            ("famosos", lambda e=ganho: base_famosos(le("../dados/famosos.csv"), filmes, e), ATRIBUTOS_FAMOSOS, ORIGEM_FAMOSOS, "famoso recomendado"),
            ("filmes", lambda e=ganho: base_filmes(le("../dados/filmes.csv"), e), ATRIBUTOS_FILMES, ORIGEM_FILMES, "recomendação")]:
        base, arvore, linhas, _ = montador()
        testa(nome, base, linhas, atributos, origem, objetivo)
        sem_resposta(nome, base, linhas, atributos, origem, objetivo)
        ordem = list(atributos)
        fixa = media_com_outra_ordem(montador, atributos, origem, objetivo, lambda ls, a: -ordem.index(a))
        pior = media_com_outra_ordem(montador, atributos, origem, objetivo, lambda ls, a: -ganho(ls, a))
        print(f"{nome}: media de perguntas com ordem fixa {fixa:.2f}, escolhendo sempre o pior atributo {pior:.2f}")
