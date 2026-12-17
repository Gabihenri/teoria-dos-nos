# AH.7.503 — regularidade dos totais por peso de Hamming

## Observação
No censo AH.494, as oito assinaturas ((\alpha,\beta,\gamma)in\{0,1\}^3) têm totais que dependem apenas do peso de Hamming (k=\alpha+\beta+\gamma):

| k | Total por assinatura de peso k |
|---:|---:|
| 0 | 50.352 |
| 1 | 112.728 |
| 2 | 124.248 |
| 3 | 67.416 |

Logo, dentro de cada camada de peso, todas as assinaturas têm a mesma multiplicidade total. A soma das oito classes é 828.696.

## Estatuto
Este é um resultado computacional exato para o censo finito especificado. O padrão sugere uma possível simetria combinatória que permute os três parâmetros de incidência, mas a igualdade dos totais, isoladamente, não prova uma ação de (S_3) sobre as configurações. A explicação estrutural fica como conjectura aberta.

## Verificação
O verificador reconstrói independentemente os histogramas a partir do construtor AH.494, agrupa as oito assinaturas pelo peso de Hamming e exige igualdade exata dentro de cada grupo, além dos quatro totais indicados.

## Escopo
Estatística de uma família auxiliar de trocas em árvores geradoras; não é invariante topológico de nós ou links.
