# Escreve as regras de um .BCM em texto, no formato que o manual do Expert SINTA usa
import sys
import bcm

FIXOS = {-1: "DESCONHECIDO", -2: "Sim", -3: "Não"}


def lista(caminho, saida):
    b = bcm.ler(caminho)
    var = {v["cod"]: v["nome"] for v in b["variaveis"]}
    val = {v["cod"]: v["nome"] for v in b["valores"]}
    nome = lambda c: FIXOS.get(c) or val[c]
    with open(saida, "w") as f:
        f.write(b["nome"] + "\n\nObjetivos:\n")
        for o in b["objetivos"]: f.write(var[o["var"]] + "\n")
        f.write("\nVariáveis:\n")
        for v in b["variaveis"]:
            valores = [x["nome"] for x in sorted(b["valores"], key=lambda x: x["pos"]) if x["var"] == v["cod"]]
            tipo = "multivalorada" if v["multi"] else "univalorada"
            if len(valores) > 12: valores = valores[:12] + [f"... ({len(valores)} valores)"]
            f.write(f"{v['nome']} ({tipo}): {', '.join(valores) or 'Sim, Não'}\n")
        f.write("\nRegras:\n")
        for n, r in enumerate(sorted(b["regras"], key=lambda r: r["x"]), 1):
            f.write(f"\nRegra {n} - {r['nome']}\n")
            conectivo = "SE"
            for t in b["caudas"]:
                if t["regra"] != r["cod"]: continue
                f.write(f"{conectivo} {var[t['var']]} {t['op']} {nome(t['val'])}\n")
                conectivo = "OU" if t["conect"] == 1 else "E"
            entao = "ENTÃO"
            for h in b["cabecas"]:
                if h["regra"] != r["cod"]: continue
                f.write(f"{entao} {var[h['var']]} = {nome(h['val'])} CNF {round(h['cnf'] * 100)}%\n")
                entao = "     "


if __name__ == "__main__":
    lista(sys.argv[1], sys.argv[2])
