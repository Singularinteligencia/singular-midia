"""Story 'Fim da 6x1: Dino dá cinco dias para o governo explicar decreto e portaria' (03/12/2026). Base visual: fim6x1_cni_portaria."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE
from fim6x1_excecoes import base, rodape, texto, SW, SH


def story1(path):
    img, d = base("FIM DA 6X1 · STF")
    y = 520
    for t, c in [("Dino dá 5 dias", WHITE), ("para o governo", WHITE), ("explicar a 5x2.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 150), fill=c); y += 180
    y += 60
    itens = [
        ("O que aconteceu", "Em 2/12, o ministro Flávio Dino (STF) deu cinco dias para o governo explicar, artigo por artigo, o Decreto 13.173/2026 e a Portaria MTE 2.041/2026, contestados pela CNI."),
        ("O que ele pediu", "Ao MTE: balanço dos acordos e convenções dos últimos 30 dias, se haverá novas portarias e quais setores ainda têm situações sem regra."),
        ("Para o DP", "A decisão não suspende o calendário. Até o plenário julgar, valem 42 horas e duas folgas a partir de 16/12."),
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
    texto(d, y, "Fontes: O Povo, Rádio Pampa e Brasil 247 (2/12).", size=48, fill=DIM, gap=70)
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
