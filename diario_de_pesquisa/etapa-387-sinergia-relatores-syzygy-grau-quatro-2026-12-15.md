# Etapa 387 — Levantamento da sinergia entre relatores em grau quatro — 15/12/2026

## Objetivo

Investigar a única dependência entre as classes iniciais de grau 3 dos três relatores e verificar se ela gera uma obstrução adicional em grau 4.

## Dependência inicial

As classes iniciais satisfazem L1 + L2 + L3 = 0. Como L1 e L2 são independentes, o núcleo da aplicação que envia os três geradores formais de relações às classes iniciais tem posto 1, gerado por (1,1,1).

## Cálculo do levantamento

Se D_i denota a diferença de grau 4 entre R_i e log(r_i^-1), a discrepância associada à dependência é D1 + D2 + D3. Em coordenadas Lyndon de grau 4:
D1 + D2 + D3 = -e_0021 + 2e_0122 - e_0211 + 3e_0212 + e_0221.

O cálculo racional exato mostra que ela pertence ao ideal de conjugação cruzada:
D1 + D2 + D3 = -2[X3,L1] - [X1,L2] + [X2,L2] - [X3,L2].

Todos os coeficientes são inteiros. Portanto, a primeira sinergia entre os relatores não introduz uma nova classe obstrutiva no quociente de grau 4.

## Síntese com a etapa 386

O ideal tem dimensão 6. Ao adicionar D1 ou D2 individualmente, o posto sobe para 7; D3 já pertence ao ideal. As três discrepâncias juntas continuam acrescentando somente uma dimensão. No quociente, a soma D1+D2+D3 é zero: a dependência de grau 3 levanta sem defeito adicional em grau 4.

## Limites

Este resultado resolve apenas a primeira dependência homogênea e seu levantamento linearizado até grau 4. Não classifica todas as sinergias não lineares nem as relações de ordem superior, e não prova igualdade ou desigualdade dos fechos normais ou dos grupos apresentados.
