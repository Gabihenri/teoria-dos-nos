# Etapa 386 — Ideal inicial de grau quatro e conjugações cruzadas — 15/12/2026

## Pergunta

A etapa 385 só permitia conjugar cada relator por si mesmo. Aqui ampliamos o teste: permitimos deslocamentos de grau quatro produzidos por conjugação de qualquer um dos relatores por qualquer gerador livre.

## Ideal inicial relevante

As classes iniciais independentes de grau 3 são L1 e L2, com coordenadas Lyndon 012 e 021. A terceira classe satisfaz L3 = -L1-L2. Logo, o ideal homogêneo de grau 4 gerado pelas relações iniciais é span_Q{[Xj,Lk]: j=1,2,3; k=1,2}. Sua dimensão calculada na base de Lyndon de grau 4 é 6.

## Resultado exato

| Diferença | Posto após inclusão | Pertence ao ideal? |
|---|---:|---|
| D1 = R1 - log(r1^-1) | 7 | Não |
| D2 = R2 - log(r2^-1) | 7 | Não |
| D3 = R3 - log(r3^-1) | 6 | Sim |

A terceira diferença possui a decomposição inteira D3 = -[X3,L1] - 2[X3,L2]. As duas primeiras diferenças não pertencem nem ao espaço vetorial racional gerado pelas seis direções cruzadas. Juntas, as três discrepâncias acrescentam apenas uma dimensão ao ideal: o posto total sobe de 6 para 7.

## Interpretação

O teste de grau 4 é mais forte que o da etapa 385 porque permite conjugadores provenientes de qualquer relator, não apenas do relator correspondente. Duas discrepâncias sobrevivem a esse teste ampliado; a terceira é absorvida por uma combinação inteira de direções cruzadas.

A conclusão é sobre o ideal inicial graduado, com a identificação de geradores mantida fixa. Não é uma classificação de todas as transformações de um conjunto normal gerador. Não prova que os fechos normais ou os grupos apresentados sejam diferentes.

## Reprodutibilidade

O script reconstrói a base de Lyndon, as duas classes independentes de grau 3, as seis colunas de colchetes, e verifica os postos e a decomposição inteira de D3 com aritmética racional exata. O certificado é comparado integralmente.
