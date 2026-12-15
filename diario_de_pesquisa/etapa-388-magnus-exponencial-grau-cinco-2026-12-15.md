# Etapa 388 — Magnus exponencial e teste linearizado em grau cinco — 15/12/2026

## Objetivo

Estender a comparação exponencial de Magnus dos relatores de grau 4 para grau 5, preservando a identificação fixa dos geradores. A rotina reconstrói os logaritmos não comutativos, converte-os à base de Lyndon e confirma que os dados de graus 3 e 4 reproduzem exatamente os certificados anteriores.

## Base e dados

As dimensões da álgebra de Lie livre em três geradores são 8, 18 e 48 nos graus 3, 4 e 5, respectivamente. A base de Lyndon de grau 5 tem 48 palavras, listadas no certificado. Todas as coordenadas foram calculadas com aritmética racional exata.

As diferenças de grau 5 entre cada relator de Wirtinger e o inverso do relator candidato correspondente são não nulas. Os vetores completos constam em candidate_inverse_comparison_degree5 no certificado.

## Teste tangente de grau 5

Construímos 15 direções lineares:
- nove colchetes [X_i,Q4_Rj], com i=1,2,3 e j=1,2,3;
- seis colchetes [H2,L_k], com H2 nas três classes de grau 2 e k=1,2 para as duas classes independentes de grau 3.

A matriz racional dessas 15 colunas tem posto 15. Ao acrescentar individualmente qualquer uma das três discrepâncias, o posto sobe para 16. Ao acrescentar as três, o posto é 18. Assim, as três classes de discrepância são linearmente independentes no quociente por esse espaço tangente; a dimensão do subespaço que elas geram no quociente é 3.

## Interpretação e cautelas

Este resultado difere do levantamento da syzygy em grau 4: no teste linearizado de grau 5, a soma das três discrepâncias não desaparece no quociente. Entretanto, o espaço usado é apenas o espaço de direções de primeira ordem. O teste não inclui termos quadráticos de conjugação, correções não lineares das syzygies, nem todas as operações de Andrews–Curtis/Nielsen. Portanto, não é lícito promovê-lo a uma obstrução completa de igualdade de fechos normais ou de isomorfismo dos grupos.

## Reprodutibilidade

O script verifica a reprodução integral dos certificados de graus 3 e 4, recalcula as coordenadas de grau 5 e compara o resultado integralmente com este certificado. A execução é automatizada pelo workflow Stage 388.
