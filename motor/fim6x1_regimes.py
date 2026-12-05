"""Carrossel e story 'Fim da 6x1: Portaria MTE 2.141 define jornadas especiais' (05/12/2026). Base visual: fim6x1_esocial."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE, titulo, par
from fim6x1_excecoes import base, rodape, texto, SW, SH
from fim6x1_decreto_assinado import caixas

KICK = "FIM DA 6X1 · PORTARIA MTE"
TOTAL = 4
FONTES = "Fontes: Ministério do Trabalho e Emprego (gov.br) e Migalhas (4/12/2026)."


def pag(d, n):
    kicker(d, KICK)
    d.text((W - MARGIN, MARGIN - 20), f"{n}/{TOTAL}", font=f(MED, 34), fill=DIM, anchor="ra")


def capa(d):
    kicker(d, KICK)
    y = titulo(d, 800, [("Jornadas especiais", WHITE), ("já têm regra", ORANGE), ("na 5x2.", ORANGE)], size=140, lh=166)
    y += 70
    par(d, y, "O Ministério do Trabalho publicou em 3/12 a Portaria MTE nº 2.141/2026, com regras de compensação e de folgas para categorias com jornada especial e para quem fica dias fora da base.", f(LIGHT, 52), GREY)
    d.text((MARGIN, H - 430), "arraste para o lado", font=f(REG, 42), fill=DIM)
    footer(d)


def muda(d):
    pag(d, 2)
    y = titulo(d, 430, [("O que muda ", WHITE), ("na prática", ORANGE)], size=96, lh=112)
    y += 70
    y = caixas(d, y, [
        ("QUEM", "Jornalistas, radialistas, telefonistas, telemarketing, minas de subsolo, artistas e técnicos de espetáculos e serviços auxiliares do transporte aéreo."),
        ("REGRA", "Podem compensar jornada só por acordo ou convenção coletiva, com média mensal dentro do limite semanal e dois repousos por semana."),
        ("+7 DIAS", "Motoristas de longa distância, petroleiros, aquaviários, aeronautas e mineração remota que fiquem mais de 7 dias seguidos fora da base."),
        ("FOLGAS", "Repousos adiados são apurados por ciclo de trabalho, sem compensar saldo entre ciclos. A norma coletiva fixa os limites."),
    ], tagw=440)
    footer(d)


def tele(d):
    pag(d, 3)
    y = titulo(d, 430, [("Telemarketing ", WHITE), ("até 30 horas", ORANGE)], size=96, lh=112)
    y += 70
    y = caixas(d, y, [
        ("16/12/26", "Por acordo ou convenção: até 7h12 por dia, limite de 36 horas semanais e dois repousos."),
        ("16/12/27", "Por acordo ou convenção: até 6h48 por dia, limite de 34 horas semanais."),
        ("16/12/28", "6 horas por dia e 30 horas semanais, com as pausas incluídas e sem redução de salário."),
    ], tagw=440)
    y += 40
    par(d, y, "A portaria altera a NR-17. A empresa deve revisar a avaliação ergonômica e levar as medidas ao PGR.", f(LIGHT, 50), GREY)
    footer(d)


def fazer(d):
    pag(d, 4)
    y = titulo(d, 430, [("O que o DP faz ", WHITE), ("no sistema", ORANGE)], size=96, lh=112)
    y += 80
    itens = [
        "Marcar no cadastro quem está em categoria ou regime especial",
        "Conferir a convenção ou o acordo antes de aplicar compensação",
        "Controlar no ponto, por ciclo, os repousos devidos, concedidos e pendentes",
        "Parametrizar limites diário e semanal do telemarketing por etapa",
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
    y = par(d, y, "A Singular configura jornadas, ponto e folha para as regras da 5x2. Fala com a gente.", f(LIGHT, 50), GREY)
    d.text((MARGIN, H - 470), FONTES, font=f(REG, 36), fill=DIM)
    footer(d)


def story1(path):
    img, d = base("FIM DA 6X1 · PORTARIA MTE")
    y = 560
    for t, c in [("Jornada especial", WHITE), ("tem regra", ORANGE), ("na 5x2.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 150), fill=c); y += 180
    y += 60
    itens = [
        ("Portaria MTE 2.141", "Publicada em 3/12. Jornalistas, radialistas, telemarketing e outras categorias só compensam jornada por acordo ou convenção coletiva."),
        ("Fora da base", "Motoristas, petroleiros, aquaviários, aeronautas e mineração remota: folgas adiadas por ciclo quando passam de 7 dias fora."),
        ("Telemarketing", "Transição até 16/12/2028, quando o limite passa a 30 horas semanais."),
    ]
    for tag, t in itens:
        lines = wrap(d, t, f(REG, 54), SW - 2 * MARGIN - 120)
        h = 150 + len(lines) * 78
        rr(d, [MARGIN, y, SW - MARGIN, y + h], fill=SURF, r=40)
        d.text((MARGIN + 60, y + 50), tag.upper(), font=f(BOLD, 44), fill=ORANGE)
        yy = y + 120
        for l in lines:
            d.text((MARGIN + 60, yy), l, font=f(REG, 54), fill=WHITE); yy += 78
        y += h + 40
    y += 30
    texto(d, y, "Fontes: MTE (gov.br) e Migalhas (4/12).", size=48, fill=DIM, gap=70)
    rodape(d)
    img.save(path, quality=93)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for i, (nome, fn) in enumerate([("capa", capa), ("muda", muda), ("tele", tele), ("fazer", fazer)], 1):
        card(f"{out}/{i}_{nome}.jpg", fn)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    for n in os.listdir(out):
        im = Image.open(f"{out}/{n}")
        size = (540, 960) if n.startswith("story") else (540, 675)
        im.resize(size, Image.LANCZOS).save(f"{prev}/{n}", quality=82)
