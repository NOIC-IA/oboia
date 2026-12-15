"""Normaliza os scores selecionados no leaderboard de cada prova."""

import csv
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DESTINO = ROOT / "normalizados"
BASELINES = {
    "formatos": Decimal("0.692"),
    "dialogos": Decimal("0.4861"),
    "impostor": Decimal("0"),
}
SCORES_NOIC = {
    "formatos": Decimal("0.92"),
    "dialogos": Decimal("0.67"),
    "impostor": Decimal("1"),
}


def normalizar(score, baseline, maximo):
    if score <= baseline:
        return Decimal(0)
    return (score - baseline) / (maximo - baseline) * Decimal(100)


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    notas_por_participante = {}
    for prova, baseline in BASELINES.items():
        with (ROOT / "raw" / f"{prova}-submissions.csv").open(
            newline="", encoding="utf-8-sig"
        ) as arquivo:
            submissoes = list(csv.DictReader(arquivo))
        for linha in submissoes:
            notas_por_participante.setdefault(linha["Owner"], {})
        selecionadas = [
            linha for linha in submissoes
            if linha["Status"] == "Finished" and linha["On Leaderboard"] == "True"
        ]
        maximo = max(Decimal(linha["Score"]) for linha in selecionadas)
        referencia = max(SCORES_NOIC[prova], maximo)
        selecionadas.sort(key=lambda linha: (-Decimal(linha["Score"]), linha["Owner"]))
        with (DESTINO / f"{prova}.csv").open("w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow([
                "participante", "submissao", "score_original", "baseline",
                "score_noic", "score_maximo_alunos", "score_referencia", "nota_normalizada",
            ])
            for linha in selecionadas:
                score = Decimal(linha["Score"])
                nota = normalizar(score, baseline, referencia)
                notas_por_participante.setdefault(linha["Owner"], {})[prova] = nota
                escritor.writerow([
                    linha["Owner"], linha["Submission ID"], linha["Score"],
                    baseline, SCORES_NOIC[prova], maximo, referencia, f"{nota:.10f}",
                ])

    ranking = sorted(
        notas_por_participante.items(),
        key=lambda item: (-sum(item[1].values()), item[0]),
    )
    with (DESTINO / "ranking_final.csv").open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["posicao", "participante", *BASELINES, "score_total"])
        for posicao, (participante, notas) in enumerate(ranking, start=1):
            escritor.writerow([
                posicao, participante,
                *(f"{notas.get(prova, Decimal(0)):.10f}" for prova in BASELINES),
                f"{sum(notas.values()):.10f}",
            ])


if __name__ == "__main__":
    main()
