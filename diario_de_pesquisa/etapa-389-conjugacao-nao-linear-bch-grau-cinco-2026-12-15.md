# Etapa 389 — Termos não lineares de conjugação BCH em grau cinco — 15/12/2026

## Pergunta

A dimensão residual 3 encontrada na etapa 388 persiste quando se acrescentam os termos quadráticos de conjugação que efetivamente aparecem até grau cinco?

## Fórmula utilizada

Para (Q=Q_3+Q_4+Q_5+O(6)) e (A=A_1+A_2+O(3)), a conjugação tem logaritmo

[
e^{operatorname{ad}A}Q
=Q_3+Q_4+Q_5+[A_1,Q_3]
+[A_1,Q_4]+[A_2,Q_3]
+\frac12[A_1,[A_1,Q_3]]+O(6).
]

Na comparação de grau 5, as direções incluídas são:
1. ([X_i,Q_{4,j}]), para os três relatores;
2. ([H_{2,k},L_{3,j}]), para as duas classes independentes de grau 3;
3. a polarização completa de ([A_1,[A_1,L_{3,j}]]), incluindo termos diagonais e mistos.

Os fatores racionais não alteram o espaço linear gerado; a implementação mantém aritmética racional exata.

## Resultado

Foram geradas 27 colunas de direção BCH. O posto é 24. Cada discrepância individual eleva o posto para 25; as três juntas elevam o posto para 27. Logo, o subespaço gerado pelas três discrepâncias no quociente tem dimensão 3.

Portanto, **a dimensão residual 3 persiste** depois de incluir todos os termos de conjugação BCH de grau 5 para um relator fixo, incluindo os termos quadráticos em (A_1).

## Limites

Este não é o ideal inicial completo do fecho normal. O cálculo ainda não inclui produtos de conjugados de relatores distintos, combinações não lineares entre relatores, correções superiores de syzygies, nem transformações gerais de Andrews–Curtis/Nielsen. A persistência da dimensão residual neste modelo é evidência algébrica mais forte que o teste linear da etapa 388, mas não prova desigualdade dos fechos normais ou dos grupos.

## Reprodutibilidade

O script calcula novamente os logaritmos de Magnus, confere os dados publicados de graus 3 e 4, gera a base Lyndon de dimensão 48, constrói as 27 direções BCH e calcula os postos sobre (mathbb Q). O certificado completo contém as coordenadas e os rótulos de todas as direções.
