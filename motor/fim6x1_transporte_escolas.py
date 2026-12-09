"""Story 'Fim da 6x1: transporte e escolas pedem mais prazo ao STF' (09/12/2026). Base visual: fim6x1_dino_prazo."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE
from fim6x1_excecoes import base, rodape, texto, SW, SH


def story1(path):
    img, d = base("FIM DA 6X1 · STF")
    y = 520
    for t, c in [("Transporte e", WHITE), ("escolas pedem", WHITE), ("mais prazo.", ORANGE)]:
        d.text((MARGIN, y), t, font=f(BOLD, 150), fill=c); y += 180
    y += 60
    itens = [
        ("Transporte (CNT)", "Pede ao STF que o segundo repouso semanal seja adiado nas concessões e contratos públicos de transporte."),
        ("Escolas (Confenen)", "Pede a suspensão das novas regras até haver critério para não elevar a folha. Estudo do setor fala em folha 17,3% maior."),
        ("Para o DP", "São pedidos, não decisões. Até o STF julgar, valem 42 horas e duas folgas a partir de 16/12."),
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
    texto(d, y, "Fontes: CNN Brasil (8/12) e Jota (7/12).", size=48, fill=DIM, gap=70)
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
