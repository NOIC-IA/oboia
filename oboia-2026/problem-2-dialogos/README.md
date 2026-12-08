# Diálogos - OBOIA 2026
Problema criado por Miguel Cyrineu

Lula Molusco anotou falas que ouviu da casa do Bob Esponja, mas esqueceu quem
disse cada uma. A tarefa é treinar
um classificador que identifique se uma fala em inglês pertence a Patrick,
classe `0`, ou a Bob Esponja, classe `1`.

O enunciado completo e as instruções de submissão da prova estão no
[README_original.md](README_original.md).

## Dados

As 6.118 falas de treino e as 1.251 de teste público estão em quatro CSVs,
acompanhadas dos rótulos:

| Arquivo | Conteúdo |
|---|---|
| [data/train.csv](data/train.csv) | Falas de treino, com as colunas `id` e `text`. |
| [data/train_ans.csv](data/train_ans.csv) | Personagem de cada fala de treino, nas colunas `id` e `y`. |
| [data/public_test.csv](data/public_test.csv) | Falas de teste público, com as colunas `id` e `text`. |
| [data/public_test_ans.csv](data/public_test_ans.csv) | Rótulos do teste público, nas colunas `id` e `y`. |

Todas as falas de um episódio ficam na mesma divisão dos dados. Assim,
o modelo é avaliado em diálogos de episódios que não viu
durante o treino.

## Notebooks

| Material | Português | English |
|---|---|---|
| Baseline: frequência das palavras | [baseline-ptbr.ipynb](baseline-ptbr.ipynb) | [baseline-en.ipynb](baseline-en.ipynb) |
| Ensemble: DeBERTa + TF-IDF e atributos de estilo | [solution-ptbr.ipynb](solution-ptbr.ipynb) | [solution-en.ipynb](solution-en.ipynb) |

O baseline atribui pesos às palavras a partir de suas ocorrências nas falas
de cada personagem. Para classificar uma fala, soma os pesos das palavras
e aplica a função sigmoide, obtendo uma probabilidade entre 0 e 1.

O ensemble usa soft voting com pesos iguais entre dois modelos: uma regressão
logística sobre TF-IDF e medidas de estilo, como comprimento da frase e
frequência de pontuação, e uma DeBERTa-v3-base ajustada com as falas de treino.
A probabilidade final é a média das probabilidades dos dois modelos.

## Execução

Abra o notebook no Jupyter e execute as células em ordem, com os quatro CSVs em uma pasta `data/` junto do notebook.

## Avaliação

A métrica principal é o macro-F1. O baseline está salvo com as saídas de uma
execução em que obteve **0,4846 no teste público**.

Ao final da execução, os notebooks salvam `predictions.csv` com as colunas
`id` e `probability`, preservando a ordem das falas de teste. A probabilidade
é de a fala ter sido dita por Bob Esponja; valores maiores ou iguais a `0,5`
correspondem à classe `1`.
