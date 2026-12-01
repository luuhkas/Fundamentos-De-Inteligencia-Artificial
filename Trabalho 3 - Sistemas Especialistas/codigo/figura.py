# Desenha o comeco das duas arvores de decisao (imagens/arvore-*.png). Precisa do Graphviz (dot).
import subprocess
from gera import le, base_famosos, base_filmes, ATRIBUTOS_FAMOSOS, ATRIBUTOS_FILMES


def desenha(arvore, nomes, niveis, saida, ramos=None):
    linhas = ['digraph G {', 'rankdir=LR; nodesep=0.12; ranksep=0.9;',
              'node [shape=box, fontname="Times-Roman", fontsize=11, margin="0.10,0.05"];',
              'edge [fontname="Times-Roman", fontsize=10, arrowsize=0.6];']
    conta = [0]

    def no(a, nivel):
        conta[0] += 1
        eu = f"n{conta[0]}"
        if "filhos" not in a:
            linhas.append(f'{eu} [label="{len(a["itens"])}", shape=plaintext];')
        elif nivel == niveis:
            linhas.append(f'{eu} [label="{nomes[a["atributo"]]}?\\n({len(a["itens"])} itens) ...", style=dashed];')
        else:
            linhas.append(f'{eu} [label="{nomes[a["atributo"]]}?\\n({len(a["itens"])} itens)"];')
            for valor, filho in a["filhos"].items():
                if nivel == 0 and ramos and valor not in ramos: continue
                linhas.append(f'{eu} -> {no(filho, nivel + 1)} [label="{valor}"];')
        return eu

    no(arvore, 0)
    linhas.append("}")
    subprocess.run(["dot", "-Tpng", "-Gdpi=130", "-o", saida], input="\n".join(linhas).encode())


if __name__ == "__main__":
    filmes = le("../dados/filmes.csv")
    desenha(base_famosos(le("../dados/famosos.csv"), filmes)[1], ATRIBUTOS_FAMOSOS, 3, "../imagens/arvore-famosos.png",
            ramos=["pessoa real"])
    desenha(base_filmes(filmes)[1], ATRIBUTOS_FILMES, 2, "../imagens/arvore-filmes.png")
