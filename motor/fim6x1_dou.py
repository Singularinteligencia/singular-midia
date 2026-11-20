"""Stories 'Fim da 6x1: decreto no Diário Oficial' (20/11/2026). Base visual: fim6x1_merito."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE
from fim6x1_excecoes import base, rodape, texto, SW, SH

FONTES = "Fontes: Canal Rural e Diário do Transporte (19/11)."


def blocos(d, y, itens):
    for tag, t in itens:
        lines = wrap(d, t, f(REG, 56), SW - 2 * MARGIN - 120)
        h = 150 + len(lines) * 80
        rr(d, [MARGIN, y, SW - MARGIN, y + h], fill=SURF, r=40)
        d.text((MARGIN + 60, y + 50), tag.upper(), font=f(BOLD, 44), fill=ORANGE)
        yy = y + 120
        for l in lines:
            d.text((MARGIN + 60, yy), l, font=f(REG, 56), fill=WHITE); yy += 80
        y += h + 40
    return y


def story1(path):
    img, d = base("FIM DA 6X1 · DIÁRIO OFICIAL")
    y = 560
    for t, c in [("Decreto publicado:", WHITE), ("o salário-hora", WHITE), ("muda na folha.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 150), fill=c); y += 180
    y += 70
    y = blocos(d, y, [
        ("Novo divisor", "Hoje 220. Passa a 210 em 16/12/2026 (42 horas) e a 200 em 16/12/2027 (40 horas)."),
        ("Exemplo", "Salário de R$ 3.000: a hora vai de R$ 13,64 para R$ 14,29 e depois R$ 15,00. A hora extra acompanha."),
        ("Atenção", "Se lei, convenção, acordo ou o contrato já preveem divisor menor, vale o mais favorável ao empregado."),
    ])
    texto(d, y + 30, FONTES, size=50, fill=DIM, gap=72)
    rodape(d)
    img.save(path, quality=93)


def story2(path):
    img, d = base("FIM DA 6X1 · DIÁRIO OFICIAL")
    y = 560
    for t, c in [("Quem entra", WHITE), ("na regra nova.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 160), fill=c); y += 190
    y += 70
    y = blocos(d, y, [
        ("Alcance", "Empregados urbanos, rurais e domésticos e, no que couber, trabalhadores avulsos."),
        ("Turnos e 12x36", "Turno ininterrupto de revezamento: 6 horas por dia, salvo acordo. Na 12x36, compensar ou pagar extra se a média do mês passar o limite."),
        ("Próximo passo", "Ministério do Trabalho anunciou para 23/11 a primeira portaria sobre repouso e regimes especiais."),
    ])
    texto(d, y + 30, FONTES, size=50, fill=DIM, gap=72)
    rodape(d)
    img.save(path, quality=93)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    story1(f"{out}/story1.jpg")
    story2(f"{out}/story2.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    for n in ("story1.jpg", "story2.jpg"):
        Image.open(f"{out}/{n}").resize((540, 960), Image.LANCZOS).save(f"{prev}/{n}", quality=82)
