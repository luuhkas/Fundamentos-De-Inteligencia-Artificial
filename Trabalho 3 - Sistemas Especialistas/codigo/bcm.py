# Leitor e gravador do formato .BCM do Expert SINTA 1.1 (a partir de EXSYSTEM.PAS)
import struct, unicodedata

CAB = bytes([45, 12, 189, 22, 99, 40, 243, 151, 202, 34])

class Leitor:
    def __init__(self, dados): self.d = dados; self.p = 0
    def bytes(self, n):
        b = self.d[self.p:self.p+n]; self.p += n; return b
    def int(self): return struct.unpack("<h", self.bytes(2))[0]
    def bool(self): return self.bytes(1)[0] != 0
    def texto(self, tam=256):
        b = self.bytes(tam); return b[1:1+b[0]].decode("cp1252"), b   # ShortString

def real48(b):
    # Real48 do Turbo Pascal: 1 byte expoente, 39 bits mantissa, 1 bit sinal
    if b[0] == 0: return 0.0
    mant = int.from_bytes(b[1:6], "little"); sinal = -1 if mant >> 39 else 1
    mant &= (1 << 39) - 1
    return sinal * (1 + mant / (1 << 39)) * 2.0 ** (b[0] - 129)

def para_real48(x):
    if x == 0: return bytes(6)
    import math
    sinal = 1 if x < 0 else 0; x = abs(x)
    e = math.floor(math.log2(x)); m = x / 2.0 ** e - 1
    mant = int(round(m * (1 << 39)))
    if mant >> 39: mant = 0; e += 1
    return bytes([e + 129]) + (mant | (sinal << 39)).to_bytes(5, "little")

def ler(caminho):
    d = open(caminho, "rb").read(); r = Leitor(d); b = {}
    assert r.bytes(10) == CAB, "nao e um .BCM 1.1"
    b["senha"] = r.texto()[1]; b["permissao"] = r.int(); b["usa_senha"] = r.bool()
    b["nome"] = r.texto()[0]; b["autores"] = r.texto()[0]
    b["abertura"] = [r.texto()[0] for _ in range(r.int())]
    b["ajuda"] = r.texto()[0]; b["mostra_abertura"] = r.bool()
    b["formulas_cnf"] = [(r.texto()[0], r.bool()) for _ in range(3)]
    b["variaveis"] = [dict(cod=r.int(), nome=r.texto()[0], multi=r.bool(), numerica=r.bool()) for _ in range(r.int())]
    b["valores"] = [dict(cod=r.int(), nome=r.texto()[0], var=r.int(), pos=r.int()) for _ in range(r.int())]
    b["cabecas"] = [dict(regra=r.int(), var=r.int(), val=r.int(), cnf=real48(r.bytes(6))) for _ in range(r.int())]
    b["caudas"] = [dict(regra=r.int(), var=r.int(), op=r.texto(3)[0], val=r.int(), conect=r.int(), neg=r.bool()) for _ in range(r.int())]
    b["regras"] = [dict(cod=r.int(), nome=r.texto()[0], x=r.int()) for _ in range(r.int())]
    b["formulas"] = [dict(cod=r.int(), texto=r.texto()[0]) for _ in range(r.int())]
    qs = []
    for _ in range(r.int()):
        q = dict(var=r.int(), pergunta=r.texto()[0]); q["motivo"] = [r.texto()[0] for _ in range(r.int())]; q["usa_cnf"] = r.bool(); qs.append(q)
    b["perguntas"] = qs
    b["objetivos"] = [dict(var=r.int(), mostra=r.bool()) for _ in range(r.int())]
    b["contextos"] = [dict(cod=r.int(), ctx=r.int()) for _ in range(r.int())]
    b["prioridade"] = r.int(); b["cnf_minimo"] = real48(r.bytes(6)); b["examina_tudo"] = r.bool()
    assert r.p == len(d), "sobrou byte no arquivo"
    return b

def para_cp1252(s):
    # o Sinta usa a tabela de caracteres do Windows; letra que nao existe nela perde o acento
    saida = b""
    for letra in s:
        try:
            saida += letra.encode("cp1252")
        except UnicodeEncodeError:
            base = unicodedata.normalize("NFKD", letra.replace("ı", "i")).encode("ascii", "ignore")
            saida += base or b"?"
    return saida


class Gravador:
    def __init__(self): self.b = bytearray()
    def int(self, x): self.b += struct.pack("<h", x)
    def bool(self, x): self.b += b"\x01" if x else b"\x00"
    def texto(self, s, tam=256):
        c = para_cp1252(s); assert len(c) < tam, "texto longo demais: " + s
        self.b += bytes([len(c)]) + c + bytes(tam - 1 - len(c))

def gravar(b, caminho):
    g = Gravador(); g.b += CAB
    g.texto(""); g.int(b.get("permissao", 3)); g.bool(False)          # sem senha
    g.texto(b["nome"]); g.texto(b["autores"])
    g.int(len(b["abertura"]))
    for l in b["abertura"]: g.texto(l)
    g.texto(b.get("ajuda", "")); g.bool(b.get("mostra_abertura", True))
    for _ in range(3): g.texto(""); g.bool(True)                       # formulas padrao de CNF
    g.int(len(b["variaveis"]))
    for v in b["variaveis"]: g.int(v["cod"]); g.texto(v["nome"]); g.bool(v["multi"]); g.bool(v["numerica"])
    g.int(len(b["valores"]))
    for v in b["valores"]: g.int(v["cod"]); g.texto(v["nome"]); g.int(v["var"]); g.int(v["pos"])
    g.int(len(b["cabecas"]))
    for h in b["cabecas"]: g.int(h["regra"]); g.int(h["var"]); g.int(h["val"]); g.b += para_real48(h["cnf"])
    g.int(len(b["caudas"]))
    for t in b["caudas"]:
        g.int(t["regra"]); g.int(t["var"]); g.texto(t["op"], 3); g.int(t["val"]); g.int(t["conect"]); g.bool(t["neg"])
    g.int(len(b["regras"]))
    for r in b["regras"]: g.int(r["cod"]); g.texto(r["nome"]); g.int(r["x"])
    g.int(len(b.get("formulas", [])))
    for f in b.get("formulas", []): g.int(f["cod"]); g.texto(f["texto"])
    g.int(len(b["perguntas"]))
    for q in b["perguntas"]:
        g.int(q["var"]); g.texto(q["pergunta"]); g.int(len(q["motivo"]))
        for m in q["motivo"]: g.texto(m)
        g.bool(q["usa_cnf"])
    g.int(len(b["objetivos"]))
    for o in b["objetivos"]: g.int(o["var"]); g.bool(o["mostra"])
    g.int(len(b.get("contextos", [])))
    for c in b.get("contextos", []): g.int(c["cod"]); g.int(c["ctx"])
    g.int(b.get("prioridade", 1)); g.b += para_real48(b.get("cnf_minimo", 0.5)); g.bool(b.get("examina_tudo", False))
    open(caminho, "wb").write(bytes(g.b))
