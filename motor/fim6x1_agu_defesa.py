"""Story 'Fim da 6x1: governo defende 16/12 no STF' (13/12/2026). Base visual: fim6x1_pgr_adiamento."""
import sys, os
sys.path.insert(0, "/home/claude")
from fim6x1_pgr_adiamento import story
from brand import WHITE, ORANGE


def story1(path):
    story(path, "FIM DA 6X1 · AGU",
          [("Governo", WHITE), ("defende 16/12", WHITE), ("no STF.", ORANGE)],
          [("O que aconteceu", "Em 12/12, a AGU enviou ao STF a defesa do decreto e da portaria da 5x2 e pediu que o início em 16/12 seja mantido."),
           ("O governo", "Lula e o ministro Luiz Marinho afirmaram que não há necessidade de adiar. A PGR havia pedido mais prazo."),
           ("Para o DP", "O plenário virtual julga na segunda (14) e na terça (15). Até lá vale 16/12: 42 horas e duas folgas prontas no ponto e na folha.")],
          "Fontes: Agência Estado, TV Sim e Metrópoles (12/12).")


if __name__ == "__main__":
    out, prev = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True); os.makedirs(prev, exist_ok=True)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    Image.open(f"{out}/story1.jpg").resize((540, 960), Image.LANCZOS).save(f"{prev}/story1.jpg", quality=82)
