# Resultados normalizados

Os arquivos [formatos.csv](formatos.csv), [dialogos.csv](dialogos.csv) e
[impostor.csv](impostor.csv) trazem as notas normalizadas por prova, junto com os
scores originais e os valores usados no cálculo. Foram consideradas apenas as submissões
concluídas e selecionadas no leaderboard do Codabench.

## Normalização

Em cada prova, o baseline vale zero e a referência para 100 pontos é o maior
valor entre o score do NOIC e o melhor score dos alunos:

```text
referencia = max(score_noic, score_maximo_alunos)
nota = 0, se score <= baseline
nota = (score - baseline) / (referencia - baseline) * 100, caso contrário
```

Se um aluno superar o score do NOIC, seu score passa a ser a referência e ele
recebe 100 pontos. Se todos ficarem abaixo do NOIC, a referência continua sendo
o score do NOIC e nenhum aluno recebe 100. Um score no meio do caminho entre o
baseline e a referência vale 50 pontos. Por exemplo, com baseline 0,50 e
referência 0,90, um score 0,60 resulta em
`(0,60 - 0,50) / (0,90 - 0,50) * 100 = 25`.

Os CSVs usam ponto decimal e mantêm os scores originais na escala de 0 a 1.
As notas normalizadas vão de 0 a 100 e são arredondadas para dez casas decimais
apenas na gravação.

## Valores de referência

| Prova | Métrica | Baseline | Score do NOIC | Maior score dos alunos | Referência para 100 |
| --- | --- | ---: | ---: | ---: | ---: |
| Formatos | Acurácia | 0,692 | 0,92 | 0,954 | 0,954 |
| Diálogos | Macro-F1 | 0,4861 | 0,67 | 0,6669371180 | 0,67 |
| Impostor | Pontuação | 0,00 | 1,00 | 1,00 | 1,00 |

Os scores do NOIC são os declarados nos enunciados das provas.
Para refazer o cálculo, execute na raiz deste repositório:

```sh
python resultados/normalizar.py
```

