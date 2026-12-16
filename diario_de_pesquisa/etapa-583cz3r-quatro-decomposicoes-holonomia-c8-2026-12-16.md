# Etapa 583-CZ.3-R — verificação da holonomia pelas quatro decomposições de C8

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Status:** homologada como lema algébrico/computacional; censo global ponderado ainda em aberto.

## Objetivo

Preparar a contagem ponderada dos ciclos C8 por classe de holonomia em (\mathbb F_5^*\), garantindo que o valor atribuído a um ciclo não dependa de qual das quatro decomposições em dois caminhos de três arestas foi escolhida.

## Fórmula de assinatura de caminho

Para um caminho de três arestas com coeficientes ordenados (w_1,w_2,w_3\in\mathbb F_5^*\), define-se
[
s(P)=\frac{w_1w_3}{w_2}\pmod 5.
]

Ao remover duas arestas opostas do ciclo C8, restam dois caminhos de três arestas (P,Q) e as duas arestas cruzadas (x_1,x_2). Se os cruzamentos removidos ocupam posições (k) e (k+4) na orientação cíclica, a holonomia é:
[
h(C)=
\begin{cases}
s(P)s(Q)/(x_1x_2),& k\text{ ímpar},\\
(x_1x_2)/(s(P)s(Q)),& k\text{ par}.
\end{cases}
pmod 5.
]

A paridade aparece porque, em uma das duas configurações, os caminhos são percorridos no sentido row-to-column e, na outra, column-to-row. O verificador calcula as duas formas e exige igualdade com a holonomia obtida diretamente pelas oito arestas.

## Verificação

O script `scripts/verify_stage583cz3r_f5_c8_decompositions.py` testou:
- todos os 65.536 suportes bipartidos (4\times4), com rótulos não nulos determinísticos em (\mathbb F_5);
- 18.432 ciclos C8;
- as quatro decomposições de cada ciclo, totalizando 73.728 verificações;
- 100 matrizes retangulares ponderadas aleatórias, com 17.095 ciclos e 68.380 decomposições;
- invariância da classe não orientada sob reescalas diagonais independentes de linhas e colunas.

Contagens nas instâncias de teste:
- (\{1,4\}): 10.240 ciclos (4\times4);
- (\{2,3\}): 8.192 ciclos (4\times4);
- nas matrizes retangulares aleatórias: 8.474 e 8.621 ciclos, respectivamente.

Essas frequências são apenas estatísticas das instâncias de teste e não podem ser extrapoladas para a matriz completa.

## CI e artefato

- Run: `49742353820`
- Job: `153233778610`
- Conclusão: `success`
- Artefato: `16972134152`
- SHA-256 do ZIP: `6683d6a151d6f552bedbbdc433291b063cd85a49ffeb32b68e41f3bf397b4429`
- Script: `scripts/verify_stage583cz3r_f5_c8_decompositions.py`
- Workflow: `.github/workflows/verify-stage583cz3r.yml`

## Conclusão e limite

A fórmula de assinatura de caminho é consistente com a holonomia orientada em todas as quatro decomposições testadas. Isso permite construir um contador ponderado que agrupe caminhos por assinatura em (\mathbb F_5^*\), mantendo as correções de interseção por vértices internos.

**Ainda não foi calculada a distribuição das classes ({1,4}) e ({2,3}) nos 157.435.838.818 ciclos C8 da matriz completa.** A próxima etapa é implementar e validar o contador por histogramas de assinatura, primeiro em componentes pequenos e depois em lotes maiores. Também não há alegação de que essa distribuição seja um invariante topológico do enlace.
