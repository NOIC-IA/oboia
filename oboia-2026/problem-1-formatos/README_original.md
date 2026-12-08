# Formatos (OBOIA 2026, problema 1)

Problema por Miguel Cyrineu Vale.

> Ao entrar na casa do Patrick, você encontra dezenas de desenhos espalhados e misturados pelo chão. Patrick resolveu desenhar a si mesmo e ao seu melhor amigo, o Bob Esponja. O problema é que ele desenhou muitos, cada um de um jeito, e agora não sabe mais qual é qual.
> 
> Patrick pediu a sua ajuda para organizar a bagunça. Construa um modelo capaz de dizer, para cada desenho, qual dos dois amigos foi desenhado.

## Descrição da tarefa

Sua tarefa será fazer um classificador binário de imagens, onde cada imagem mostra um personagem desenhado:
| Classe | Personagem  | Forma                                              |
| ------ | ----------- | -------------------------------------------------- |
| 0      | Patrick     | estrela-do-mar de cinco membros, de contorno suave |
| 1      | Bob Esponja | esponja retangular, de contorno irregular          |
## Dados

| Divisão       | Patrick (0) | Bob Esponja (1) | Rótulos disponíveis? |
| ------------- | ----------- | --------------- | -------------------- |
| Treino        | 800         | 800             |                     Sim|
| Teste público | 200         | 200             |                     Sim|
| Teste privado | 500         | 500             |                     Não|
Os conjuntos privados têm deformações que não aparecem nos dados públicos, além de mais variação de textura, cor, fundo, posição e qualidade, então seu modelo será bastante avaliado pela capacidade de generalização.

## Entrada
train.csv: colunas id, filename
train_ans.csv: colunas id, y (0 ou 1)
train_images/: imagens JPEG RGB de 224×224
public_test.csv: colunas id, filename
public_test_ans.csv: rótulos do teste público, apenas no starting kit
public_test_images/: imagens a classificar

Durante a avaliação, public_test.csv e public_test_images/ são substituídos pelos dados privados, e não há arquivo de respostas.

## Saída
O programa deve criar um arquivo predictions.csv com uma linha por imagem de teste, neste formato:
```csv
id,probability
shape_e9bfa07bca7c3e02,0.93
shape_d9107577a6644288,0.04
```
`probability` ∈ [0, 1] é a probabilidade de a imagem ser do Bob Esponja (classe 1), e valores ≥ 0,5 contam como classe 1.

## Avaliação

A métrica principal é a acurácia:

$\text{Acurácia} = \frac{\text{num. de acertos}}{\text{num. total de imagens}}$

A fase preliminar usa o conjunto privado A, e a classificação final usa o conjunto privado B. O Codabench também mostra macro-F1, ROC-AUC e log loss como métricas auxiliares, mas a classificação principal é ordenada pela acurácia.

No leaderboard oculto, o baseline obteve 0,69, e o melhor score atingido pelo departamento do NOIC foi 0,92.

## Submissão

Envie um ZIP contendo, na raiz, exatamente um notebook (.ipynb), ou então main.py ou solution.py. O programa deve gerar predictions.csv.
