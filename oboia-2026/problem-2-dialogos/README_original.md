# Diálogos (OBOIA 2026, problema 2)

Problema por Miguel Cyrineu.

>Toda noite, Lula Molusco ouve uma gritaria vinda da casa do vizinho, o Bob Esponja, e não consegue pregar o olho. Furioso, ele começou a anotar cada frase que ouvia através da parede, para poder fazer uma reclamação às autoridades.
>>
>Só tem um problema: Lula Molusco já esqueceu quem disse cada frase. E, como as autoridades da Fenda do Biquíni são rigorosas, as anotações sem o autor de cada fala não valem como prova e a denúncia não é aceita.
>
> Lula Molusco pediu a sua ajuda. Treine um modelo capaz de identificar qual dos dois amigos disse cada frase.

## Descrição da tarefa

Sua tarefa é fazer um classificador binário de texto, onde cada exemplo é uma fala, em inglês, tirada do desenho:

| Classe | Personagem  |
| ------ | ----------- |
| 0      | Patrick     |
| 1      | Bob Esponja |
Cada episódio aparece em uma única divisão dos dados, então o modelo precisa funcionar em episódios que não viu durante o treino. Ou seja, decorar falas ou contextos específicos os episódios de treino não te dará um score bom.

## Dados

| Divisão         | Patrick (0) | Bob Esponja (1) | Total | Rótulos disponíveis? |
| --------------- | ----------- | --------------- | ----- | -------------------- |
| Treino          | 2.752       | 3.366           | 6.118 | ✅                    |
| Teste público   | 563         | 688             | 1.251 | ✅                    |
| Teste privado A | 541         | 666             | 1.207 |                     Não|
## Entrada
    
	train.csv: colunas id, text
    train_ans.csv: colunas id, y (0 ou 1)
    public_test.csv: colunas id, text
    public_test_ans.csv: rótulos do teste público, apenas no starting kit

Por exemplo:

``` 
id,text
dlg_27a3844c8f0b32,♪ Fresh or not ♪ 
```

Durante a avaliação, public_test.csv é substituído pelo conjunto privado, e não há arquivo de respostas.
## Saída
O programa deve criar um arquivo predictions.csv com uma linha por fala de teste, no formato:

```
id,probability
dlg_127d0d63382b2c,0.81
dlg_27a3844c8f0b32,0.12
```

`probability` ∈ [0, 1] é a probabilidade de a fala ser do Bob Esponja (classe 1), e valores ≥ 0,5 contam como classe 1.

## Avaliação

A métrica principal é o macro-F1, que dá a mesma importância aos dois personagens:

$ \text{macro-F1}=\frac{F1_{Patrick}+F1_{Bob Esponja}}{2} $

A fase preliminar usa o conjunto privado A, e a classificação final usa o conjunto privado B.

No leaderboard oculto, o baseline obteve 0,49, e o melhor score atingido pelo departamento do NOIC foi 0,67.

Cada notebook começa com o enunciado completo, avalia o modelo no teste público e gera `predictions.csv` no formato usado na prova. O baseline soma pesos calculados a partir da frequência das palavras nas falas de cada personagem. A solução combina, em partes iguais, uma DeBERTa ajustada no treino e uma regressão logística sobre TF-IDF e medidas de estilo.

## Resultados
Envie um ZIP contendo, na raiz, main.py, solution.py ou exatamente um notebook (.ipynb). O programa deve gerar predictions.csv.
