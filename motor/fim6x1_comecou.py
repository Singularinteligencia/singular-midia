"""Carrossel e story 'Fim da 6x1: a 5x2 começou hoje e o STF manteve 16/12' (16/12/2026). Base visual: fim6x1_regimes."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE, titulo, par
from fim6x1_decreto_assinado import caixas
from fim6x1_pgr_adiamento import story

KICK = "FIM DA 6X1 · COMEÇOU"
TOTAL = 3
FONTES = "Fontes: Agência Brasil, Metrópoles, DGABC, O Tempo e Contábeis (9 a 16/12/2026)."


def pag(d, n):
    kicker(d, KICK)
    d.text((W - MARGIN, MARGIN - 20), f"{n}/{TOTAL}", font=f(MED, 34), fill=DIM, anchor="ra")


def capa(d):
    kicker(d, KICK)
    y = titulo(d, 800, [("A 5x2 começou hoje.", WHITE), ("O STF manteve 16/12.", ORANGE)], size=140, lh=166)
    y += 70
    par(d, y, "O Supremo formou maioria para rejeitar o adiamento pedido por confederações patronais. Desde hoje, 16/12/2026, vale a primeira etapa da Emenda Constitucional 141/2026.", f(LIGHT, 52), GREY)
    d.text((MARGIN, H - 430), "arraste para o lado", font=f(REG, 42), fill=DIM)
    footer(d)


def muda(d):
    pag(d, 2)
    y = titulo(d, 430, [("O que muda ", WHITE), ("na prática", ORANGE)], size=96, lh=112)
    y += 70
    caixas(d, y, [
        ("42H", "O limite semanal cai de 44 para 42 horas, sem redução de salário."),
        ("2 FOLGAS", "Escala 5x2, com dois repousos remunerados por semana."),
        ("8H24", "Sem acordo ou convenção, as 42 horas podem ser distribuídas em cinco dias de até 8h24, sem hora extra nos 24 minutos (decisão do relator Flávio Dino)."),
        ("16/12/27", "Segunda etapa: o limite cai para 40 horas semanais."),
    ], tagw=440)
    footer(d)


def fazer(d):
    pag(d, 3)
    y = titulo(d, 430, [("O que o DP faz ", WHITE), ("no sistema", ORANGE)], size=96, lh=112)
    y += 80
    itens = [
        "Ativar no ponto as escalas de 42 horas com as duas folgas",
        "Trocar o divisor do salário-hora de 220 para 210",
        "Revisar hora extra, DSR e banco de horas pela nova jornada",
        "Enviar a alteração de jornada (S-2206) ao eSocial até 15/01/2027",
    ]
    for i, t in enumerate(itens, 1):
        lines = wrap(d, t, f(MED, 50), W - 2 * MARGIN - 300)
        h = max(190, 80 + len(lines) * 70)
        rr(d, [MARGIN, y, W - MARGIN, y + h], fill=SURF, outline=LINE, w=3, r=36)
        d.text((MARGIN + 70, y + h / 2), f"0{i}", font=f(BOLD, 64), fill=ORANGE, anchor="lm")
        yy = y + (h - len(lines) * 70) / 2
        for l in lines:
            d.text((MARGIN + 230, yy), l, font=f(MED, 50), fill=WHITE); yy += 70
        y += h + 32
    y += 40
    par(d, y, "A Singular configura jornadas, ponto e folha para a 5x2. Fala com a gente.", f(LIGHT, 50), GREY)
    d.text((MARGIN, H - 470), FONTES, font=f(REG, 34), fill=DIM)
    footer(d)


def story1(path):
    story(path, "FIM DA 6X1 · COMEÇOU",
          [("Começou hoje:", WHITE), ("42 horas", ORANGE), ("e 5x2.", ORANGE)],
          [("O STF", "Formou maioria e rejeitou o adiamento. A primeira etapa vale desde hoje, 16/12."),
           ("O que vale", "Limite de 42 horas semanais e duas folgas remuneradas, sem redução de salário. Em 16/12/2027, 40 horas."),
           ("Para o DP", "A jornada nova já vale hoje. O envio da alteração (S-2206) ao eSocial vai até 15/01/2027.")],
          "Fontes: Agência Brasil, Metrópoles e Contábeis.")


if __name__ == "__main__":
    out, prev = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True); os.makedirs(prev, exist_ok=True)
    for i, (nome, fn) in enumerate([("capa", capa), ("muda", muda), ("fazer", fazer)], 1):
        card(f"{out}/{i}_{nome}.jpg", fn)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    for n in os.listdir(out):
        im = Image.open(f"{out}/{n}")
        size = (540, 960) if n.startswith("story") else (540, 675)
        im.resize(size, Image.LANCZOS).save(f"{prev}/{n}", quality=82)
