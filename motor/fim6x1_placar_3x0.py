"""Story 'Fim da 6x1: STF tem 3 a 0 para manter 16/12' (15/12/2026). Base visual: fim6x1_pgr_adiamento."""
import sys, os
sys.path.insert(0, "/home/claude")
from fim6x1_pgr_adiamento import story
from brand import WHITE, ORANGE


def story1(path):
    story(path, "FIM DA 6X1 · STF",
          [("3 a 0 para", WHITE), ("manter", WHITE), ("16/12.", ORANGE)],
          [("O placar", "Alexandre de Moraes e Cármen Lúcia acompanharam o relator Flávio Dino. Até a tarde de segunda (14), eram três votos por manter as 42 horas a partir de quarta (16)."),
           ("O prazo", "O plenário virtual fecha às 23h59 de hoje (15). Se a análise não terminar, a liminar de Dino continua valendo."),
           ("Para o DP", "Amanhã é o primeiro dia da nova jornada. Confira se as escalas de 42h e as duas folgas já estão ativas no ponto e na folha.")],
          "Fontes: Terra, Metrópoles e CNN Brasil (14/12).")


if __name__ == "__main__":
    out, prev = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True); os.makedirs(prev, exist_ok=True)
    story1(f"{out}/story1.jpg")
    from PIL import Image
    Image.open(f"{out}/story1.jpg").resize((540, 960), Image.LANCZOS).save(f"{prev}/story1.jpg", quality=82)
