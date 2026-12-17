"""Stories 'Fim da 6x1: MTE diz que 46,4% dos acordos coletivos estão fora da 5x2' (17/12/2026). Base visual: fim6x1_pgr_adiamento."""
import sys, os
sys.path.insert(0, "/home/claude")
from fim6x1_pgr_adiamento import story
from brand import WHITE, ORANGE

FONTE = "Fontes: Ministério do Trabalho, via Metrópoles e Bahia Notícias (16/12)."


def story1(path):
    story(path, "FIM DA 6X1 · NORMAS COLETIVAS",
          [("46,4% dos", WHITE), ("acordos fora", WHITE), ("da 5x2.", ORANGE)],
          [("O levantamento", "O Ministério do Trabalho analisou 37.405 acordos e convenções em vigor: 17.365 têm regras incompatíveis com a 5x2."),
           ("Onde mais", "Indústria (4.950), transporte e logística (3.485) e hotelaria, alimentação e turismo (2.561)."),
           ("Ressalva", "Segundo o ministro Luiz Marinho, há acordos já firmados que ainda não foram registrados no sistema.")],
          FONTE)


def story2(path):
    story(path, "FIM DA 6X1 · PARA O DP",
          [("Confira a", WHITE), ("sua norma", WHITE), ("coletiva.", ORANGE)],
          [("Jornada", "Para o ministério, a norma está fora da regra se prevê jornada acima de 42 horas semanais ou uma folga só (6x1, 5x1)."),
           ("Piso", "Piso salarial calculado sobre 44 horas semanais ou 220 horas mensais."),
           ("Hora extra", "Hora extra paga só depois de 44 horas semanais. Achou alguma dessas cláusulas? Revise com o sindicato.")],
          FONTE)


if __name__ == "__main__":
    out, prev = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True); os.makedirs(prev, exist_ok=True)
    story1(f"{out}/story1.jpg"); story2(f"{out}/story2.jpg")
    from PIL import Image
    for n in ("story1", "story2"):
        Image.open(f"{out}/{n}.jpg").resize((540, 960), Image.LANCZOS).save(f"{prev}/{n}.jpg", quality=82)
