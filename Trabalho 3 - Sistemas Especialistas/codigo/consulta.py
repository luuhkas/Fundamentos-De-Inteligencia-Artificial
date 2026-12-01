# Faz uma consulta no terminal usando o simulador, com as mesmas perguntas e na mesma
# ordem do Expert SINTA. Uso: python3 consulta.py famosos   ou   python3 consulta.py filmes
import sys
from base import SIM, NAO, DESCONHECIDO
from gera import le, base_famosos, base_filmes
from motor import Motor


def pergunta_no_terminal(base):
    nome_var = {c: n for n, c in base.var.items()}
    textos = {q["var"]: q["pergunta"] for q in base.b["perguntas"]}

    def responde(var):
        opcoes = [(v["cod"], v["nome"]) for v in sorted(base.b["valores"], key=lambda v: v["pos"]) if v["var"] == var]
        if not opcoes: opcoes = [(SIM, "Sim"), (NAO, "Não")]
        print("\n" + textos.get(var, nome_var[var]))
        for i, (_, nome) in enumerate(opcoes, 1): print(f"  {i}. {nome}")
        r = input("número da opção (Enter = não sei): ").strip()
        return opcoes[int(r) - 1][0] if r.isdigit() and 1 <= int(r) <= len(opcoes) else DESCONHECIDO
    return responde


if __name__ == "__main__":
    qual = sys.argv[1] if len(sys.argv) > 1 else "famosos"
    filmes = le("../dados/filmes.csv")
    if qual == "famosos":
        base, objetivo = base_famosos(le("../dados/famosos.csv"), filmes)[0], "famoso recomendado"
    else:
        base, objetivo = base_filmes(filmes)[0], "recomendação"
    m = Motor(base, pergunta_no_terminal(base))
    m.procura(base.var[objetivo])
    nome_val = {v["cod"]: v["nome"] for v in base.b["valores"]}
    achados = sorted(m.memoria[base.var[objetivo]].items(), key=lambda x: -x[1])
    print("\n" + objetivo.upper())
    if achados[0][0] == DESCONHECIDO: print("  nenhum valor encontrado")
    else:
        for cod, cnf in achados: print(f"  {cnf * 100:5.1f}%  {nome_val[cod]}")
    print(f"\n{len(m.perguntas)} perguntas, {len(m.aceitas)} regras aceitas")
