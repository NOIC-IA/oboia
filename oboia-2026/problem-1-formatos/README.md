# Formatos - OBOIA 2026
Problema criado por Miguel Cyrineu 

Patrick misturou seus desenhos de si mesmo e do Bob Esponja e precisa de ajuda
para separá-los. A tarefa é classificar cada imagem como Patrick, classe `0`,
ou Bob Esponja, classe `1`. Como as cores não identificam o personagem,
o modelo precisa reconhecer as formas e os detalhes dos desenhos.

O enunciado completo e as instruções de submissão da prova estão no
[README_original.md](README_original.md).

## Dados

São 1.600 imagens de treino e 400 de teste público, todas em JPEG RGB de
224×224 pixels. Cada conjunto tem o mesmo número de desenhos dos dois
personagens.

| Arquivo ou pasta | Conteúdo |
|---|---|
| [data/train.csv](data/train.csv) | IDs e nomes dos arquivos das imagens de treino, nas colunas `id` e `filename`. |
| [data/train_ans.csv](data/train_ans.csv) | Classes das imagens de treino, nas colunas `id` e `y`. |
| `data/train_images/` | Imagens de treino. |
| [data/public_test.csv](data/public_test.csv) | IDs e nomes dos arquivos das imagens de teste público. |
| [data/public_test_ans.csv](data/public_test_ans.csv) | Classes das imagens de teste público. |
| `data/public_test_images/` | Imagens de teste público. |

## Notebooks

| Material | Português | English |
|---|---|---|
| Baseline: pixels reduzidos e regressão logística | [baseline-ptbr.ipynb](baseline-ptbr.ipynb) | [baseline-en.ipynb](baseline-en.ipynb) |
| Solução: ResNet18 pré-treinada | [solution-ptbr.ipynb](solution-ptbr.ipynb) | [solution-en.ipynb](solution-en.ipynb) |

O baseline converte cada imagem para tons de cinza e a reduz para 8×8 pixels.
Uma regressão logística recebe esses 64 valores e aprende a distinguir os
personagens.

O notebook da ResNet18 adapta uma rede pré-treinada no ImageNet para reconhecer
os dois personagens. Primeiro treina uma nova camada de classificação e depois
ajusta também o último bloco residual.

## Execução

Execute o notebook a partir desta pasta, com os dados em `data/`. Se as imagens
ainda não estiverem extraídas, coloque `formatos-dados.zip` junto do notebook
para que ele extraia os CSVs e as imagens públicas. No Colab ou Kaggle, envie
o ZIP junto do notebook.

## Avaliação

A avaliação usa acurácia. O resultado público abaixo foi reproduzido no
notebook, e o privado vem do registro de validação da organização.

| Modelo | Teste público | Teste privado da prova |
|---|---:|---:|
| Pixels 8×8 e regressão logística | 92,0% | 69,2% |

A acurácia cai no teste privado, que inclui deformações e variações ausentes
no treino. O baseline tem dificuldade para generalizar para esses desenhos.

Ao final da execução, os notebooks salvam `predictions.csv` com as colunas
`id` e `probability`, preservando a ordem das imagens de teste. A probabilidade
é de a imagem representar Bob Esponja; valores maiores ou iguais a `0,5`
correspondem à classe `1`.
