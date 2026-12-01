# Monta uma base do Expert SINTA em memoria e grava em .BCM
import bcm

SIM, NAO, DESCONHECIDO = -2, -3, -1
E, OU, ENTAO = 0, 1, 2

class Base:
    def __init__(self, nome, autores, abertura):
        self.b = dict(nome=nome, autores=autores, abertura=abertura, variaveis=[], valores=[],
                      cabecas=[], caudas=[], regras=[], perguntas=[], objetivos=[])
        self.var = {}      # nome -> codigo
        self.val = {}      # (nome da variavel, nome do valor) -> codigo

    def variavel(self, nome, valores, multi=False, pergunta=None, motivo=None):
        cod = len(self.var) + 1
        self.var[nome] = cod
        self.b["variaveis"].append(dict(cod=cod, nome=nome, multi=multi, numerica=False))
        for pos, v in enumerate(valores, 1):
            c = len(self.val) + 1
            self.val[(nome, v)] = c
            self.b["valores"].append(dict(cod=c, nome=v, var=cod, pos=pos))
        if pergunta:
            self.b["perguntas"].append(dict(var=cod, pergunta=pergunta, motivo=motivo or [], usa_cnf=False))

    def objetivo(self, nome):
        self.b["objetivos"].append(dict(var=self.var[nome], mostra=True))

    def codigo_valor(self, var, valor):
        if valor == "Sim": return SIM
        if valor == "Não": return NAO
        return self.val[(var, valor)]

    # premissas: lista de (variavel, valor) ligadas por E (ou por OU se ou=True)
    # conclusoes: lista de (variavel, valor, cnf de 0 a 100)
    def regra(self, nome, premissas, conclusoes, ou=False):
        cod = len(self.b["regras"]) + 1
        self.b["regras"].append(dict(cod=cod, nome=nome, x=cod))
        for i, (var, valor) in enumerate(premissas):
            ultimo = i == len(premissas) - 1
            self.b["caudas"].append(dict(regra=cod, var=self.var[var], op="=", val=self.codigo_valor(var, valor),
                                         conect=ENTAO if ultimo else (OU if ou else E), neg=False))
        for var, valor, cnf in conclusoes:
            self.b["cabecas"].append(dict(regra=cod, var=self.var[var], val=self.codigo_valor(var, valor), cnf=cnf / 100))

    def grava(self, caminho):
        bcm.gravar(self.b, caminho)
