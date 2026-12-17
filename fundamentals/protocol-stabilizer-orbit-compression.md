# AH.7.506 — compressão por órbitas dos estabilizadores

## Pergunta
Depois de reduzir as oito classes a quatro representantes de (S_3) (AH.505), podemos reduzir também os termos internos de cada histograma usando o estabilizador da assinatura representante?

## Estabilizadores
Para um representante (r=(a,b,c,u)), considere
[
G_r=\{\pi\in S_3:(r_{\pi(1)},r_{\pi(2)},r_{\pi(3)})=(a,b,c)\}.
]
A covariância AH.504 implica que o histograma do representante é invariante sob as permutações coordenadas de (G_r). Assim, os pontos de suporte em (mathbb{N}^3) podem ser agrupados em órbitas de (G_r). Basta armazenar um representante canônico de cada órbita e sua multiplicidade; os demais pontos são reconstruídos aplicando (G_r).

## Grupos esperados
- ((0,0,0,u)) e ((1,1,1,u)): estabilizador (S_3), ordem 6.
- ((0,0,1,u)): estabilizador de ordem 2, gerado pela troca das duas coordenadas iguais.
- ((0,1,1,u)): estabilizador de ordem 2, gerado pela troca das duas coordenadas iguais.

## Verificações
O verificador exige invariância de multiplicidades em cada órbita, expansão exata dos quatro histogramas representantes e reconstrução termo a termo das oito classes. Mede bytes efetivos contra AH.505, incluindo a descrição explícita dos estabilizadores e os metadados de reconstrução.

## Escopo
Codificação sem perdas para o censo auxiliar finito. Não é invariante topológico nem resultado universal de compressão. A economia só será afirmada se os tamanhos medidos forem menores.
