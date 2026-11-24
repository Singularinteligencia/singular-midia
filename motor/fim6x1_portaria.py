"""Carrossel e story 'Fim da 6x1: portaria do MTE' (24/11/2026). Base visual: fim6x1_decreto_assinado."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE, titulo, par
from fim6x1_excecoes import base, rodape, texto, SW, SH
from fim6x1_decreto_assinado import caixas

KICK = "FIM DA 6X1 · PORTARIA"
TOTAL = 5
FONTES = "Fontes: Migalhas, O Tempo e ABC+ (23 e 24/11/2026)."


def pag(d, n):
    kicker(d, KICK)
    d.text((W - MARGIN, MARGIN - 20), f"{n}/{TOTAL}", font=f(MED, 34), fill=DIM, anchor="ra")


def capa(d):
    kicker(d, KICK)
    y = titulo(d, 800, [("Saiu a portaria.", WHITE), ("As folgas têm regra.", ORANGE)], size=140, lh=166)
    y += 70
    par(d, y, "Em 23/11, o Ministério do Trabalho publicou em edição extra do Diário Oficial a Portaria MTE 2.041/2026, que detalha a aplicação da EC 141. A primeira etapa começa em 16/12.", f(LIGHT, 52), GREY)
    d.text((MARGIN, H - 430), "arraste para o lado", font=f(REG, 42), fill=DIM)
    footer(d)


def folgas(d):
    pag(d, 2)
    y = titulo(d, 430, [("As duas ", WHITE), ("folgas", ORANGE)], size=96, lh=112)
    y += 80
    caixas(d, y, [
        ("24 HORAS", "Cada repouso tem 24 horas seguidas. Um deles, de preferência, no domingo."),
        ("JUNTAS?", "Podem ser seguidas ou separadas, respeitado o intervalo mínimo entre jornadas."),
        ("ACORDO", "Convenção ou acordo pode distribuir as folgas no mês: média de duas por semana e ao menos uma a cada 6 dias seguidos de trabalho."),
        ("DOMINGO", "Quem trabalha aos domingos segue escala mensal de revezamento."),
    ], tagw=440)
    footer(d)


def regras(d):
    pag(d, 3)
    y = titulo(d, 430, [("Salário, convenção ", WHITE), ("e fiscalização", ORANGE)], size=92, lh=108)
    y += 80
    caixas(d, y, [
        ("SALÁRIO", "Sem redução de salário nem de piso da categoria."),
        ("CONVENÇÃO", "Cláusulas incompatíveis com os novos limites deixam de valer quando a obrigação passa a ser exigida."),
        ("90 DIAS", "Fiscalização com dupla visita: primeiro o auditor orienta, a multa pode vir a partir da segunda visita."),
        ("40 HORAS", "A segunda etapa, com limite de 40 horas semanais, começa em 16/12/2027."),
    ], tagw=580)
    footer(d)


def fazer(d):
    pag(d, 4)
    y = titulo(d, 430, [("O que o DP faz ", WHITE), ("no sistema", ORANGE)], size=96, lh=112)
    y += 90
    itens = [
        "Montar as escalas de dezembro com dois repousos de 24 horas",
        "Incluir o domingo no revezamento mensal de quem trabalha nesse dia",
        "Cruzar a convenção coletiva com o limite de 42 horas",
        "Atualizar jornada no ponto, na folha e no eSocial",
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
    titulo(d, y, [("Faltam 3 semanas para 16/12.", ORANGE)], size=72, lh=88)
    footer(d)


def cta(d):
    pag(d, 5)
    y = titulo(d, 760, [("A escala de dezembro já", WHITE), ("está na regra nova?", ORANGE)], size=116, lh=138)
    y += 70
    y = par(d, y, "A Singular adequa escala, ponto, folha e eSocial antes de 16/12. Ficou com dúvida? Fala com a gente.", f(LIGHT, 54), GREY)
    rr(d, [MARGIN, y + 90, MARGIN + 900, y + 260], fill=ORANGE, r=85)
    d.text((MARGIN + 450, y + 175), "Fale com a Singular", font=f(BOLD, 58), fill=(20, 20, 22), anchor="mm")
    d.text((MARGIN, H - 470), FONTES, font=f(REG, 36), fill=DIM)
    footer(d)


def story1(path):
    img, d = base("FIM DA 6X1 · PORTARIA")
    y = 600
    for t, c in [("Saiu a portaria", WHITE), ("da 5x2.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 160), fill=c); y += 190
    y += 80
    itens = [
        ("O que saiu", "Portaria MTE 2.041/2026, publicada em 23/11 em edição extra do Diário Oficial."),
        ("Folgas", "Dois repousos de 24 horas, um de preferência no domingo, seguidos ou não. Por acordo, média de duas por semana."),
        ("Fiscalização", "Dupla visita por 90 dias: orientação primeiro, multa a partir da segunda visita."),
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
    for i, (nome, fn) in enumerate([("capa", capa), ("folgas", folgas), ("regras", regras), ("fazer", fazer), ("cta", cta)], 1):
        card(f"{out}/{i}_{nome}.jpg", fn)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    for n in os.listdir(out):
        im = Image.open(f"{out}/{n}")
        size = (540, 960) if n.startswith("story") else (540, 675)
        im.resize(size, Image.LANCZOS).save(f"{prev}/{n}", quality=82)
