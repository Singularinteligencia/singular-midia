"""Carrossel e arte de WhatsApp 'Fim da 6x1: Fux leva a transição ao plenário físico' (16/11/2026).
Base visual: fim6x1 (cards 4:5) e fim6x1_excecoes (arte 9:16)."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, SURF2, LINE, titulo, par
from fim6x1_excecoes import base, rodape, texto, SW, SH

KICK = "FIM DA 6X1 · STF"
TOTAL = 5
FONTES = "Fontes: O Povo e SBT News (14 a 16/11/2026)."


def pag(d, n):
    kicker(d, KICK)
    d.text((W - MARGIN, MARGIN - 20), f"{n}/{TOTAL}", font=f(MED, 34), fill=DIM, anchor="ra")


def capa(d):
    kicker(d, KICK)
    y = titulo(d, 820, [("O STF pausou.", WHITE), ("A regra, não.", ORANGE)], size=150, lh=176)
    y += 70
    par(d, y, "O ministro Fux pediu destaque e o julgamento das regras de transição da EC 141 recomeça do zero no plenário físico. Enquanto isso, a liminar de Flávio Dino continua valendo.", f(LIGHT, 54), GREY)
    d.text((MARGIN, H - 430), "arraste para o lado", font=f(REG, 42), fill=DIM)
    footer(d)


def aconteceu(d):
    pag(d, 2)
    y = titulo(d, 430, [("O que aconteceu", WHITE)], size=96, lh=112)
    etapas = [
        ("13/11", "O STF começou a julgar, no plenário virtual, a liminar de Flávio Dino sobre a transição. Quatro ministros votaram para mantê-la.", False),
        ("14/11", "Fux pediu destaque. O caso vai ao plenário físico e os votos já dados deixam de valer.", True),
        ("PRÓXIMO PASSO", "O presidente do STF, Edson Fachin, ainda vai marcar a data. O julgamento terá sustentação oral e transmissão ao vivo.", True),
    ]
    y += 110; x = MARGIN + 30
    for i, (t, txt, on) in enumerate(etapas):
        d.ellipse([x - 26, y + 4, x + 26, y + 56], fill=ORANGE if on else (20, 20, 22), outline=ORANGE, width=6)
        tracked(d, (x + 80, y), t, f(BOLD, 46), ORANGE, 6)
        yy = par(d, y + 80, txt, f(REG, 50), WHITE, maxw=W - 2 * MARGIN - 140, x=x + 80, lh=72)
        if i < len(etapas) - 1:
            d.line([(x, y + 70), (x, yy + 60)], fill=LINE, width=6)
        y = yy + 90
    footer(d)


def vale_hoje(d):
    pag(d, 3)
    y = titulo(d, 430, [("O que vale ", WHITE), ("hoje", ORANGE)], size=96, lh=112)
    y = par(d, y + 10, "Pela liminar de Flávio Dino, em vigor até o plenário decidir:", f(LIGHT, 48), GREY)
    itens = [
        ("16/12", "Limite de 42 horas semanais."),
        ("8H24", "Sem acordo ou convenção coletiva até 15/12, o 5x2 pode ter até 8h24 por dia, sem hora extra nos 24 minutos."),
        ("8 FOLGAS", "Em casos específicos, uma folga na semana com a segunda compensada no mês: 8 folgas a cada 30 dias."),
        ("DEZ/2027", "Redução para 40 horas semanais."),
    ]
    y += 60
    for tag, t in itens:
        lines = wrap(d, t, f(REG, 50), W - 2 * MARGIN - 480)
        h = max(200, 90 + len(lines) * 70)
        rr(d, [MARGIN, y, W - MARGIN, y + h], fill=SURF, outline=LINE, w=3, r=36)
        d.text((MARGIN + 60, y + h / 2), tag, font=f(BOLD, 62), fill=ORANGE, anchor="lm")
        yy = y + (h - len(lines) * 70) / 2
        for l in lines:
            d.text((MARGIN + 420, yy), l, font=f(REG, 50), fill=WHITE); yy += 70
        y += h + 36
    par(d, y + 20, "O resultado do plenário ainda pode mudar essas regras.", f(LIGHT, 44), DIM)
    footer(d)


def fazer(d):
    pag(d, 4)
    y = titulo(d, 430, [("O que fazer ", WHITE), ("agora", ORANGE)], size=96, lh=112)
    y += 90
    itens = [
        "Revisar as escalas e os horários cadastrados no ponto",
        "Conferir a convenção coletiva da categoria",
        "Simular a folha de dezembro com a jornada de 42 horas",
        "Preparar a alteração contratual de jornada para o eSocial",
    ]
    for i, t in enumerate(itens, 1):
        lines = wrap(d, t, f(MED, 54), W - 2 * MARGIN - 300)
        h = max(210, 90 + len(lines) * 76)
        rr(d, [MARGIN, y, W - MARGIN, y + h], fill=SURF, outline=LINE, w=3, r=36)
        d.text((MARGIN + 70, y + h / 2), f"0{i}", font=f(BOLD, 64), fill=ORANGE, anchor="lm")
        yy = y + (h - len(lines) * 76) / 2
        for l in lines:
            d.text((MARGIN + 230, yy), l, font=f(MED, 54), fill=WHITE); yy += 76
        y += h + 36
    y += 50
    titulo(d, y, [("Esperar o plenário pode custar caro.", ORANGE)], size=72, lh=88)
    footer(d)


def cta(d):
    pag(d, 5)
    y = titulo(d, 760, [("Estamos adequando as jornadas dos nossos clientes", WHITE), ("desde outubro.", ORANGE)], size=120, lh=142)
    y += 70
    y = par(d, y, "Escala, ponto, folha e eSocial prontos antes de dezembro. Ficou com dúvida? Fala com a gente.", f(LIGHT, 54), GREY)
    rr(d, [MARGIN, y + 90, MARGIN + 900, y + 260], fill=ORANGE, r=85)
    d.text((MARGIN + 450, y + 175), "Fale com a Singular", font=f(BOLD, 58), fill=(20, 20, 22), anchor="mm")
    d.text((MARGIN, H - 470), FONTES, font=f(REG, 36), fill=DIM)
    footer(d)


def whatsapp(path):
    img, d = base("FIM DA 6X1 · ATUALIZAÇÃO")
    y = 600
    for t, c in [("O STF pausou.", WHITE), ("A regra, não.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 160), fill=c); y += 190
    y += 80
    itens = [
        ("O que aconteceu", "Em 14/11, o ministro Fux levou ao plenário físico do STF o julgamento das regras de transição. Ele recomeça do zero e ainda não tem data."),
        ("O que vale hoje", "A liminar de Flávio Dino segue em vigor: 42 horas semanais a partir de 16/12 e 5x2 com até 8h24 por dia, sem hora extra nos 24 minutos, se não houver acordo coletivo até 15/12."),
        ("Nossa recomendação", "Seguir com a adequação de escalas, ponto e folha. Se o plenário mudar alguma regra, ajustamos juntos."),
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
    rodape(d, "Fale com a Singular")
    img.save(path, quality=93)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for i, (nome, fn) in enumerate([("capa", capa), ("aconteceu", aconteceu), ("vale_hoje", vale_hoje), ("fazer", fazer), ("cta", cta)], 1):
        card(f"{out}/{i}_{nome}.jpg", fn)
    whatsapp(f"{out}/whatsapp.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    for n in os.listdir(out):
        im = Image.open(f"{out}/{n}")
        im.resize((im.width // 4, im.height // 4), Image.LANCZOS).save(f"{prev}/{n}", quality=82)
