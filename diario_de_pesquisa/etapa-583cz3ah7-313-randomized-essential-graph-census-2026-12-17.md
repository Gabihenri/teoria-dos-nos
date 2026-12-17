# Etapa 583-CZ.3-AH.7.313 — amostragem determinística da topologia essencial em 6×6

**Data:** 17/12/2026  
**Branch:** main  
**Base:** AH.7.311–312.

## 1. Objetivo

A AH.312 analisou em detalhe uma testemunha 6×6 com subgrafo i-essencial C4. Nesta etapa:
1. construímos uma segunda família 6×6 explícita com C4 essencial;
2. executamos uma amostragem pseudoaleatória determinística de 150.000 famílias ordenadas;
3. classificamos os grafos i-essenciais em incidências com fibra dupla inferior e fatia externa única.

A amostragem não é uma enumeração exaustiva de todas as famílias 6×6 e não sustenta, por si só, um teorema universal.

## 2. Segunda testemunha explícita com C4 essencial

Em máscaras no universo U={1,2,3,4,5,6}, a família é:
\[
(B_1,\ldots,B_6)=(8,36,15,32,59,1),
\]
ou, como conjuntos:
\[
\begin{aligned}
B_1&=\{4\},&B_2&=\{3,6\},&B_3&=\{1,2,3,4\},\\
B_4&=\{6\},&B_5&=\{1,2,4,5,6\},&B_6&=\{1\}.
\end{aligned}
\]
É cobradora e conectada. Possui C4, pois:
\[
B_3\cap B_5=\{1,2,4\}.
\]

A fibra dupla inferior é:
\[
Y=\{1,3,4,6\},\qquad
\Phi^{-1}(Y)=\{35,43\}.
\]
Os representantes diferem apenas pelo índice i=4, e I={1,2,4,6} (máscara 43).

Para:
\[
Z=\{1,2,3,4,6\},
\]
a única fatia externa que cobre Z\Y é J={3} (máscara 4).

As coberturas internas são exatamente:
\[
\mathcal K_J=
\{2,3,8,9,10,11,34,35,40,41,42,43\}.
\]
As coberturas i-essenciais são:
\[
\boxed{\mathcal E_J=\{8,9,40,41\}.}
\]
O grafo induzido tem arestas:
\[
(8,9),(8,40),(9,41),(40,41),
\]
portanto é novamente um C4 induzido.

A fibra superior tem tamanho 12. O perfil global é:
\[
D=4,\qquad P=620,\qquad P-D=616.
\]
Histograma de fibras: 8 de tamanho 1; 4 de tamanho 2; uma de tamanho 4; uma de tamanho 8; uma de tamanho 12; uma de tamanho 24.

Esta é uma segunda testemunha explícita (não uma prova de que seja não isomorfa à primeira) que reproduz o ciclo essencial.

## 3. Amostragem determinística

Amostramos 150.000 famílias ordenadas, cada uma formada por seis máscaras independentes uniformes em {1,...,63}, usando a semente fixa 7313.

Critérios de admissibilidade: cobertura do universo, conectividade do grafo de sobreposição e existência de pelo menos um par C4. Para cada família admissível, examinamos todas as fibras duplas cuja diferença entre representantes é um único índice, todas as uniões superiores e todas as fatias externas; mantivemos apenas incidências com exatamente uma fatia externa e conjunto i-essencial não vazio.

Resultados reproduzidos pelo verificador:
- famílias amostradas: 150.000;
- famílias admissíveis: 134.210;
- incidências não vazias de fatia externa única: 72.632.

### Tipos de grafos essenciais observados

| Tipo | Vértices | Arestas | Incidências |
|---|---:|---:|---:|
| vértice isolado | 1 | 0 | 67.244 |
| aresta | 2 | 1 | 5.062 |
| caminho P3 | 3 | 2 | 298 |
| ciclo C4 | 4 | 4 | 28 |
| outros tipos | — | — | 0 |

Nenhum grafo observado teve grau máximo acima de 2, ciclo-rank acima de 1 ou mais de quatro vértices essenciais.

### Multiplicidade da fibra superior

| Vértices essenciais | n_Z | Incidências |
|---:|---:|---:|
| 1 | 3 | 64.494 |
| 1 | 5 | 590 |
| 1 | 7 | 2.152 |
| 1 | 15 | 8 |
| 2 | 6 | 5.044 |
| 2 | 14 | 18 |
| 3 | 5 | 298 |
| 4 | 12 | 28 |

Nas 28 incidências C4 observadas, n_Z=12. Isso é uma regularidade da amostra, não uma lei demonstrada.

## 4. Interpretação e cautelas

Duas famílias explícitas diferentes em suas máscaras exibem C4 essencial e fibra superior de tamanho 12. A amostra também encontrou caminhos essenciais de até três vértices, mas não encontrou estruturas ramificadas ou com mais de um ciclo.

O padrão observado sugere uma possível restrição estrutural:
- os grafos essenciais parecem ser isolados, arestas, caminhos ou C4;
- os ciclos observados são sempre C4;
- o tamanho da fibra superior parece correlacionar-se com o número de vértices essenciais.

**Status:** evidência computacional exploratória. Não foi provado que o grau essencial seja sempre no máximo dois, que o tamanho essencial seja no máximo quatro, nem que C4 force n_Z=12.

A amostragem é de famílias ordenadas com repetição, não de classes de isomorfismo; famílias relacionadas por permutações podem aparecer mais de uma vez.

## 5. Artefatos e reprodutibilidade

- Verificador: scripts/verify_stage583cz3ah7_313_randomized_essential_graph_census.py
- Testes: scripts/tests/test_stage583cz3ah7_313_randomized_essential_graph_census.py
- Workflow: .github/workflows/verify-stage583cz3ah7-313.yml
- Semente fixa: 7313
- Tamanho da amostra: 150.000

## 6. Próxima etapa AH.7.314

A próxima busca deve deixar de ser puramente aleatória e explorar construções adversariais:
1. fixar a fibra dupla inferior e variar sistematicamente as coberturas internas;
2. procurar essencial com grau 3 ou mais;
3. tentar produzir dois C4 essenciais ou ciclo-rank maior que 1;
4. buscar uma fibra superior de multiplicidade diferente de 12 com C4 essencial;
5. reduzir por permutações de índices e elementos para evitar duplicatas.

A conjectura de Hall/P≥D e a conjectura principal permanecem abertas.
