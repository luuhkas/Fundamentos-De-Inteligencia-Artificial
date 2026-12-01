# Simulador da maquina de inferencia do Expert SINTA (encadeamento para tras),
# escrito a partir do manual e do codigo-fonte da shell (EXSYSTEM.PAS).
# Serve para testar a base inteira sem clicar pergunta por pergunta.
from base import E, OU, SIM, NAO, DESCONHECIDO

MINIMO = 0.5


class Motor:
    def __init__(self, base, responde):
        self.b = base.b
        self.responde = responde            # funcao: codigo da variavel -> codigo do valor escolhido
        self.memoria = {}                   # variavel -> {valor: cnf}  (memoria de trabalho)
        self.perguntas = []                 # variaveis perguntadas, na ordem
        self.usadas = set()
        self.aceitas = []
        self.multi = {v["cod"]: v["multi"] for v in self.b["variaveis"]}
        self.caudas = {}
        self.cabecas = {}
        for t in self.b["caudas"]: self.caudas.setdefault(t["regra"], []).append(t)
        for h in self.b["cabecas"]: self.cabecas.setdefault(h["regra"], []).append(h)
        self.ordem = [r["cod"] for r in sorted(self.b["regras"], key=lambda r: r["x"])]
        self.conclui = {}                   # variavel -> regras que concluem ela, na ordem
        for r in self.ordem:
            for h in self.cabecas[r]:
                if r not in self.conclui.setdefault(h["var"], []): self.conclui[h["var"]].append(r)

    def procura(self, var):
        if var in self.memoria: return
        if var not in self.conclui:         # nenhuma regra conclui: pergunta ao usuario
            self.perguntas.append(var)
            self.memoria[var] = {self.responde(var): 1.0}
            return
        achou = False
        for regra in self.conclui[var]:
            if achou and not self.multi[var]: break
            if regra in self.usadas: continue
            cnf = self.avalia(regra)
            self.usadas.add(regra)
            if cnf >= MINIMO:
                self.aceitas.append(regra)
                for h in self.cabecas[regra]:
                    m = self.memoria.setdefault(h["var"], {})
                    novo = cnf * h["cnf"]
                    antigo = m.get(h["val"], 0) if self.multi[h["var"]] else 0
                    if not self.multi[h["var"]]: m.clear()
                    m[h["val"]] = antigo + novo - antigo * novo
                achou = True
        if var not in self.memoria: self.memoria[var] = {DESCONHECIDO: 1.0}

    def compara(self, t):
        self.procura(t["var"])
        cnf = self.memoria[t["var"]].get(t["val"], 0.0)
        return 1 - cnf if t["op"] == "<>" else cnf

    # premissas ligadas so por E ou so por OU (e assim que as bases sao geradas)
    def avalia(self, regra):
        caudas = self.caudas[regra]
        if caudas[0]["conect"] == OU:
            total = 0.0
            for t in caudas:
                c = self.compara(t)
                total = total + c - total * c
                if total >= MINIMO: break       # ja passou do minimo: nao olha o resto
            return total
        total = 1.0
        for t in caudas:
            total *= self.compara(t)
            if total < MINIMO: return 0.0       # ja falhou: nao pergunta o resto
        return total


# respostas: dicionario codigo da variavel -> codigo do valor. O que faltar conta como "nao sei".
def consulta(base, respostas, objetivo):
    m = Motor(base, lambda var: respostas.get(var, DESCONHECIDO))
    m.procura(base.var[objetivo])
    return m
