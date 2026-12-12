"""Stories 'Fim da 6x1: PGR defende adiar a 1ª etapa' e 'STF julga em 14 e 15/12' (12/12/2026). Base visual: fim6x1_fux_virtual."""
import sys, os
sys.path.insert(0, "/home/claude")
from brand import *
from fim6x1 import rr, SURF, LINE
from fim6x1_excecoes import base, rodape, texto, SW, SH


def caixas(d, y, itens):
    for tag, t in itens:
        lines = wrap(d, t, f(REG, 54), SW - 2 * MARGIN - 120)
        h = 150 + len(lines) * 78
        rr(d, [MARGIN, y, SW - MARGIN, y + h], fill=SURF, r=40)
        d.text((MARGIN + 60, y + 50), tag.upper(), font=f(BOLD, 44), fill=ORANGE)
        yy = y + 120
        for l in lines:
            d.text((MARGIN + 60, yy), l, font=f(REG, 54), fill=WHITE); yy += 78
        y += h + 40
    return y


def story(path, kicker, titulo, itens, fonte):
    img, d = base(kicker)
    y = 480
    for t, c in titulo:
        d.text((MARGIN, y), t, font=f(BOLD, 150), fill=c); y += 180
    y += 60
    y = caixas(d, y, itens)
    y += 30
    texto(d, y, fonte, size=48, fill=DIM, gap=70)
    rodape(d)
    img.save(path, quality=93)


def story1(path):
    story(path, "FIM DA 6X1 · PGR",
          [("PGR pede", WHITE), ("mais prazo", WHITE), ("para a 5x2.", ORANGE)],
          [("O que aconteceu", "Em 11/12, o procurador-geral Paulo Gonet enviou parecer ao STF nas ações da CNI e da CNC defendendo adiar a 1ª etapa da transição."),
           ("O que ele pede", "Novo prazo para as 42 horas e a segunda folga, e também para o fim dos acordos coletivos incompatíveis."),
           ("O que fica", "O prazo final segue em dezembro de 2027, quando o teto cai para 40 horas.")],
          "Fontes: O Tempo e TV Sim (11/12).")


def story2(path):
    story(path, "FIM DA 6X1 · STF",
          [("STF decide", WHITE), ("em 14 e 15", WHITE), ("de dezembro.", ORANGE)],
          [("O julgamento", "Plenário virtual de segunda (14) até 23h55 de terça (15). Os votos anteriores foram zerados e todos votam de novo."),
           ("Hoje vale", "A decisão de Flávio Dino: 42 horas e duas folgas a partir de 16/12, com até 8h24 em cinco dias."),
           ("Para o DP", "Mantenha as escalas de 42h prontas no ponto e na folha para 16/12 e acompanhe o resultado na terça.")],
          "Fontes: CSB e JM Online (11/12).")


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    story1(f"{out}/story1.jpg"); story2(f"{out}/story2.jpg")
    from PIL import Image
    prev = sys.argv[2]
    os.makedirs(prev, exist_ok=True)
    for n in ("story1", "story2"):
        Image.open(f"{out}/{n}.jpg").resize((540, 960), Image.LANCZOS).save(f"{prev}/{n}.jpg", quality=82)
