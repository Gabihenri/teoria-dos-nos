# Etapa 583-CZ.3-AH.7.304 — folga de Hall e vizinhanças capacitadas

**Data:** 17/12/2026  
**Branch:** main

## 1. Objetivo

A AH.7.303 encontrou emparelhamento completo em todas as 167.065 famílias 5×5 admissíveis com fibras duplas. Nesta etapa, substituímos a verificação por caminhos aumentantes por uma auditoria direta da condição de Hall, calculando a folga de todo subconjunto não vazio de fibras duplas.

Para A⊆D, seja N(A) o conjunto de fibras grandes Z com n_Z≥4 que contêm pelo menos uma união Y∈A. Definimos:
\[
h(A)=\sum_{Z\in N(A)}(n_Z-1)(n_Z-3)-|A|.
\]
A condição de Hall é h(A)≥0 para todo A não vazio.

## 2. Cálculo eficiente por transformada zeta

Seja C_Z o conjunto de vértices duplos Y contidos em Z, codificado como máscara de k bits. Agregamos as capacidades por máscara:
\[
c(C)=\sum_{Z:C_Z=C}(n_Z-1)(n_Z-3).
\]
Para qualquer A:
\[
\operatorname{cap}(N(A))
=P-\sum_{C:C\cap A=\varnothing}c(C).
\]
A soma de máscaras C disjuntas de A é uma consulta de soma sobre todos os subconjuntos de complemento de A. Uma transformada zeta sobre o reticulado booleano calcula todas essas somas em O(k2^k), permitindo auditar todas as 2^k−1 condições de Hall sem executar um algoritmo de emparelhamento para cada subconjunto.

O cálculo é independente do algoritmo de caminhos aumentantes da AH.7.303 e fornece as folgas explícitas.

## 3. Censo exato 5×5

Foram examinados os 324.632 multiconjuntos de cinco geradores não vazios sobre universo de cinco elementos.

| Quantidade | Resultado |
|---|---:|
| Famílias conectadas, cobridoras e com C4 | 246.239 |
| Famílias dessa classe com D>0 | 167.065 |
| Máximo de fibras duplas D | 8 |
| Menor folga de Hall h(A) | **1** |
| Famílias com algum subconjunto de Hall apertado h(A)=0 | **0** |

Assim, em todas as famílias do censo, não apenas vale a condição de Hall: cada subconjunto não vazio A de fibras duplas tem pelo menos uma unidade inteira de capacidade excedente:
\[
\boxed{h(A)\geq1.}
\]
Isto é um resultado computacional finito, não uma prova universal.

## 4. Testemunha de folga mínima

A folga mínima 1 ocorre na família anterior:
\[
(B_1,\ldots,B_5)=(1,3,5,9,19).
\]
Suas fibras duplas são:
\[
D=\{3,5,7,9,11,13,15\}.
\]

A máscara de subconjunto minimizante é 96, isto é, os dois últimos vértices na ordenação crescente:
\[
A=\{13,15\}.
\]
A única fibra grande que contém 13 ou 15 é a união total Z=31, cuja multiplicidade é quatro. Sua capacidade é:
\[
(n_{31}-1)(n_{31}-3)=3.
\]
Portanto:
\[
h(A)=3-2=\boxed{1}.
\]

A família inteira tem D=7 e P=12, mas o subconjunto A mostra que a condição de Hall local é mais delicada que a desigualdade global P−D≥0: duas fibras duplas dependem, nessa vizinhança, de uma única fibra grande com capacidade três.

## 5. Consequência lógica e limite

A AH.7.303 já estabelecia que um emparelhamento completo implica P≥D. A AH.7.304 explicita a condição necessária e suficiente em termos de todos os subconjuntos A e mostra que, no censo 5×5, há folga estritamente positiva em cada um deles.

Não se demonstrou que h(A)≥0 (ou h(A)≥1) para dimensão arbitrária. Tampouco se provou a conjectura auxiliar P≥D em geral. A condição de Hall continua sendo o alvo estrutural.

## 6. Artefatos e validação

- scripts/verify_stage583cz3ah7_304_hall_slack.py
- scripts/tests/test_stage583cz3ah7_304_hall_slack.py
- .github/workflows/verify-stage583cz3ah7-304.yml

O verificador usa a transformada zeta para calcular todas as folgas de Hall em cada família. Os testes cobrem a testemunha explícita, o caso sem vértices duplos e um caso sintético em que uma fibra dupla não possui vizinho grande.

A execução final [50021072746](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50021072746) concluiu com sucesso: censo exato e testes unitários aprovados. Durante a auditoria, corrigimos a importação de combinações e substituímos uma expectativa incorreta de folga global 5 pela folga correta 1; o valor 5 é P−D da família, não a menor folga de Hall entre todos os subconjuntos.

## 7. Próxima etapa AH.7.305

A próxima etapa deve estudar a estrutura dos subconjuntos A de folga mínima e a forma das suas vizinhanças:
1. caracterizar famílias de fibras duplas que compartilham uma vizinhança grande muito pequena;
2. usar as representações S e S∪{i} para obter limites inferiores sobre a capacidade da vizinhança;
3. procurar uma decomposição por componentes ou por inclusões maximais que reduza a verificação de Hall;
4. ampliar o censo para dimensões maiores com amostragem dirigida e buscas de contraexemplos.

A conjectura P≥D e a conjectura principal permanecem abertas.
