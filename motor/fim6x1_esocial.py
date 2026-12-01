"""Carrossel e story 'Fim da 6x1: eSocial abre os códigos da jornada de 42h' (01/12/2026). Base visual: fim6x1_portaria."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE, titulo, par
from fim6x1_excecoes import base, rodape, texto, SW, SH
from fim6x1_decreto_assinado import caixas

KICK = "FIM DA 6X1 · ESOCIAL"
TOTAL = 5
FONTES = "Fontes: CNN Brasil, O Liberal e Jornal Contábil (30/11/2026)."


def pag(d, n):
    kicker(d, KICK)
    d.text((W - MARGIN, MARGIN - 20), f"{n}/{TOTAL}", font=f(MED, 34), fill=DIM, anchor="ra")


def capa(d):
    kicker(d, KICK)
    y = titulo(d, 800, [("O eSocial abriu.", WHITE), ("A jornada de 42h", ORANGE), ("vai para o sistema.", ORANGE)], size=134, lh=160)
    y += 70
    par(d, y, "Desde 1º/12, o eSocial aceita os novos códigos de jornada da Nota Técnica S-1.3 nº 08/2026. As empresas têm até 15/01/2027 para informar a mudança.", f(LIGHT, 52), GREY)
    d.text((MARGIN, H - 430), "arraste para o lado", font=f(REG, 42), fill=DIM)
    footer(d)


def muda(d):
    pag(d, 2)
    y = titulo(d, 430, [("O que muda ", WHITE), ("no eSocial", ORANGE)], size=96, lh=112)
    y += 80
    caixas(d, y, [
        ("S-2206", "Contratos ativos recebem alteração com a carga horária semanal e o novo tipo de jornada."),
        ("CÓDIGOS", "O campo de tipo de jornada ganha os códigos 13 a 19. Para alterações a partir de 16/12, os códigos 3, 4, 5 e 6 deixam de ser aceitos."),
        ("S-2200", "Quem for admitido a partir de 16/12 já entra com os códigos novos."),
        ("PRAZO", "Envio até 15/01/2027. O prazo é só do eSocial: a jornada de 42 horas vale desde 16/12/2026."),
    ], tagw=470)
    footer(d)


def quem(d):
    pag(d, 3)
    y = titulo(d, 430, [("Quem precisa ", WHITE), ("enviar", ORANGE)], size=96, lh=112)
    y += 80
    caixas(d, y, [
        ("DISPENSA", "Quem já tem jornada de até 42 horas informada com os códigos 2 (12x36), 7 (turno ininterrupto) ou 9 (demais jornadas)."),
        ("40H", "Quem trabalha 40 horas de segunda a sexta também envia o S-2206: o sábado passa a ser o segundo repouso. A carga semanal segue 40."),
        ("FAQ", "As regras estão nas perguntas 5.9 e 5.10 do FAQ do eSocial, atualizado em 25/11."),
    ], tagw=470)
    footer(d)


def fazer(d):
    pag(d, 4)
    y = titulo(d, 430, [("O que o DP faz ", WHITE), ("no sistema", ORANGE)], size=96, lh=112)
    y += 90
    itens = [
        "Atualizar o cadastro de jornadas da folha com os códigos 13 a 19",
        "Separar quem está dispensado e quem precisa do S-2206",
        "Gerar o S-2206 em lote para os contratos ativos",
        "Ajustar a admissão para usar os códigos novos a partir de 16/12",
    ]
    for i, t in enumerate(itens, 1):
        lines = wrap(d, t, f(MED, 52), W - 2 * MARGIN - 300)
        h = max(210, 90 + len(lines) * 74)
        rr(d, [MARGIN, y, W - MARGIN, y + h], fill=SURF, outline=LINE, w=3, r=36)
        d.text((MARGIN + 70, y + h / 2), f"0{i}", font=f(BOLD, 64), fill=ORANGE, anchor="lm")
        yy = y + (h - len(lines) * 74) / 2
        for l in lines:
            d.text((MARGIN + 230, yy), l, font=f(MED, 52), fill=WHITE); yy += 74
        y += h + 36
    y += 50
    titulo(d, y, [("Prazo do envio: 15/01/2027.", ORANGE)], size=72, lh=88)
    footer(d)


def cta(d):
    pag(d, 5)
    y = titulo(d, 760, [("Sua folha já tem", WHITE), ("os códigos novos?", ORANGE)], size=116, lh=138)
    y += 70
    y = par(d, y, "A Singular configura jornadas, ponto, folha e o envio do S-2206 para a regra de 42 horas. Ficou com dúvida? Fala com a gente.", f(LIGHT, 54), GREY)
    rr(d, [MARGIN, y + 90, MARGIN + 900, y + 260], fill=ORANGE, r=85)
    d.text((MARGIN + 450, y + 175), "Fale com a Singular", font=f(BOLD, 58), fill=(20, 20, 22), anchor="mm")
    d.text((MARGIN, H - 470), FONTES, font=f(REG, 36), fill=DIM)
    footer(d)


def story1(path):
    img, d = base("FIM DA 6X1 · ESOCIAL")
    y = 600
    for t, c in [("O eSocial já", WHITE), ("aceita a 42h.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 160), fill=c); y += 190
    y += 80
    itens = [
        ("Desde 1º/12", "Novos códigos de jornada (13 a 19), pela Nota Técnica S-1.3 nº 08/2026."),
        ("Contratos ativos", "Atualização pelo evento S-2206 até 15/01/2027."),
        ("Admissões", "A partir de 16/12, já com os códigos novos. A jornada de 42 horas vale desde essa data."),
    ]
    for tag, t in itens:
        lines = wrap(d, t, f(REG, 56), SW - 2 * MARGIN - 120)
        h = 150 + len(lines) * 80
        rr(d, [MARGIN, y, SW - MARGIN, y + h], fill=SURF, r=40)
        d.text((MARGIN + 60, y + 50), tag.upper(), font=f(BOLD, 44), fill=ORANGE)
        yy = y + 120
        for l in lines:
            d.text((MARGIN + 60, yy), l, font=f(REG, 56), fill=WHITE); yy += 80
        y += h + 40
    y += 30
    texto(d, y, FONTES, size=50, fill=DIM, gap=72)
    rodape(d)
    img.save(path, quality=93)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for i, (nome, fn) in enumerate([("capa", capa), ("muda", muda), ("quem", quem), ("fazer", fazer), ("cta", cta)], 1):
        card(f"{out}/{i}_{nome}.jpg", fn)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    for n in os.listdir(out):
        im = Image.open(f"{out}/{n}")
        size = (540, 960) if n.startswith("story") else (540, 675)
        im.resize(size, Image.LANCZOS).save(f"{prev}/{n}", quality=82)
