"""Story 'Fim da 6x1: Dino leva o mérito direto ao plenário' (18/11/2026). Base visual: fim6x1_destaque."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE
from fim6x1_excecoes import base, rodape, texto, SW, SH


def story1(path):
    img, d = base("FIM DA 6X1 · STF")
    y = 600
    for t, c in [("STF vai julgar", WHITE), ("o mérito direto", WHITE), ("no plenário.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 160), fill=c); y += 190
    y += 80
    itens = [
        ("O que aconteceu", "Em 17/11, Flávio Dino mudou o rito das ações da CNC e da CNI: o plenário físico vai julgar o mérito de uma vez, sem nova votação só da liminar."),
        ("Próximos passos", "Câmara, Senado e entidades têm 5 dias para se manifestar; depois AGU e PGR, 2 dias cada. Data do julgamento ainda não marcada."),
        ("Para o DP", "A liminar segue valendo até o julgamento: 42 horas e duas folgas a partir de 16/12. Sem acordo coletivo até 15/12, até 8h24 por dia em cinco dias."),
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
    texto(d, y, "Fontes: Metrópoles e Revista Fórum (17/11).", size=50, fill=DIM, gap=72)
    rodape(d)
    img.save(path, quality=93)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    Image.open(f"{out}/story1.jpg").resize((540, 960), Image.LANCZOS).save(f"{prev}/story1.jpg", quality=82)
