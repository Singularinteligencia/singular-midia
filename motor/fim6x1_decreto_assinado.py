"""Carrossel e story 'Fim da 6x1: decreto assinado' (19/11/2026). Base visual: fim6x1_carrossel_1611 e fim6x1_merito."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE, titulo, par
from fim6x1_excecoes import base, rodape, texto, SW, SH

KICK = "FIM DA 6X1 · DECRETO"
TOTAL = 4
FONTES = "Fontes: JOTA, ACidade ON e Gazeta Brasil (19/11/2026)."


def pag(d, n):
    kicker(d, KICK)
    d.text((W - MARGIN, MARGIN - 20), f"{n}/{TOTAL}", font=f(MED, 34), fill=DIM, anchor="ra")


def caixas(d, y, itens, tagw=420):
    for tag, t in itens:
        lines = wrap(d, t, f(REG, 50), W - 2 * MARGIN - tagw - 60)
        h = max(200, 90 + len(lines) * 70)
        rr(d, [MARGIN, y, W - MARGIN, y + h], fill=SURF, outline=LINE, w=3, r=36)
        d.text((MARGIN + 60, y + h / 2), tag, font=f(BOLD, 60), fill=ORANGE, anchor="lm")
        yy = y + (h - len(lines) * 70) / 2
        for l in lines:
            d.text((MARGIN + tagw, yy), l, font=f(REG, 50), fill=WHITE); yy += 70
        y += h + 36
    return y


def capa(d):
    kicker(d, KICK)
    y = titulo(d, 820, [("Decreto assinado.", WHITE), ("A 5x2 tem regra.", ORANGE)], size=150, lh=176)
    y += 70
    par(d, y, "Em 19/11, Lula assinou no Planalto o decreto que regulamenta a Emenda Constitucional 141. A primeira etapa começa em 16/12.", f(LIGHT, 54), GREY)
    d.text((MARGIN, H - 430), "arraste para o lado", font=f(REG, 42), fill=DIM)
    footer(d)


def muda(d):
    pag(d, 2)
    y = titulo(d, 430, [("O que muda ", WHITE), ("na prática", ORANGE)], size=96, lh=112)
    y += 80
    y = caixas(d, y, [
        ("16/12/26", "Limite cai de 44 para 42 horas semanais, com dois descansos remunerados e sem redução de salário."),
        ("16/12/27", "Limite passa a 40 horas semanais."),
        ("DIVISOR", "O decreto define novos divisores para o salário-hora, base da hora extra."),
        ("FOLGAS", "Se as duas folgas não couberem na mesma semana, 8 folgas a cada 30 dias."),
        ("23/11", "Ministério do Trabalho começa a publicar portarias para categorias com jornada especial."),
    ])
    par(d, y + 20, "Número e texto integral: aguardando o Diário Oficial.", f(LIGHT, 44), DIM)
    footer(d)


def fazer(d):
    pag(d, 3)
    y = titulo(d, 430, [("O que o DP faz ", WHITE), ("no sistema", ORANGE)], size=96, lh=112)
    y += 90
    itens = [
        "Cadastrar as novas escalas 5x2 e horários de 42 horas no ponto",
        "Atualizar o divisor do salário-hora na folha assim que o texto oficial sair",
        "Revisar banco de horas e regras de hora extra da convenção",
        "Enviar a alteração contratual de jornada no eSocial",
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
    titulo(d, y, [("Faltam menos de 4 semanas.", ORANGE)], size=72, lh=88)
    footer(d)


def cta(d):
    pag(d, 4)
    y = titulo(d, 760, [("Sua folha de dezembro já está", WHITE), ("na regra nova?", ORANGE)], size=120, lh=142)
    y += 70
    y = par(d, y, "A Singular adequa escala, ponto, folha e eSocial antes de 16/12. Ficou com dúvida? Fala com a gente.", f(LIGHT, 54), GREY)
    rr(d, [MARGIN, y + 90, MARGIN + 900, y + 260], fill=ORANGE, r=85)
    d.text((MARGIN + 450, y + 175), "Fale com a Singular", font=f(BOLD, 58), fill=(20, 20, 22), anchor="mm")
    d.text((MARGIN, H - 470), FONTES, font=f(REG, 36), fill=DIM)
    footer(d)


def story1(path):
    img, d = base("FIM DA 6X1 · DECRETO")
    y = 600
    for t, c in [("Lula assinou", WHITE), ("o decreto", WHITE), ("da 6x1.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 160), fill=c); y += 190
    y += 80
    itens = [
        ("O que aconteceu", "Em 19/11, no Planalto, o presidente assinou o decreto que regulamenta a EC 141. Número e texto integral ainda vão sair no Diário Oficial."),
        ("O que diz", "42 horas e dois descansos remunerados a partir de 16/12; 40 horas em 16/12/2027; novos divisores para o salário-hora."),
        ("Próximo passo", "A partir de 23/11, o Ministério do Trabalho publica portarias para categorias com jornada especial."),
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
    for i, (nome, fn) in enumerate([("capa", capa), ("muda", muda), ("fazer", fazer), ("cta", cta)], 1):
        card(f"{out}/{i}_{nome}.jpg", fn)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    for n in os.listdir(out):
        im = Image.open(f"{out}/{n}")
        im.resize((im.width // 4, im.height // 4), Image.LANCZOS).save(f"{prev}/{n}", quality=82)
