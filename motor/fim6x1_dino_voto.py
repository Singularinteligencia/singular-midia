"""Story 'Fim da 6x1: relator vota por manter 16/12' (14/12/2026). Base visual: fim6x1_pgr_adiamento."""
import sys, os
sys.path.insert(0, "/home/claude")
from fim6x1_pgr_adiamento import story
from brand import WHITE, ORANGE


def story1(path):
    story(path, "FIM DA 6X1 · STF",
          [("Relator vota", WHITE), ("por manter", WHITE), ("16/12.", ORANGE)],
          [("O voto", "No domingo (13/12), o relator Flávio Dino antecipou o voto: mantém 42 horas a partir de 16/12, com até 8h24 em cinco dias, e rejeita o adiamento pedido pela PGR."),
           ("O julgamento", "O plenário virtual vai das 9h de hoje (14) até as 23h59 de terça (15). Os demais ministros votam de novo."),
           ("Para o DP", "16/12 é quarta-feira. Deixe as escalas de 42h e as duas folgas ativas no ponto e na folha e confira o resultado na terça à noite.")],
          "Fontes: G1 e Correio Braziliense (14/12).")


if __name__ == "__main__":
    out, prev = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True); os.makedirs(prev, exist_ok=True)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    Image.open(f"{out}/story1.jpg").resize((540, 960), Image.LANCZOS).save(f"{prev}/story1.jpg", quality=82)
