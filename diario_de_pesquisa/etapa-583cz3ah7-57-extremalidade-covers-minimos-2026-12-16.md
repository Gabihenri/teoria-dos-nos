# Etapa 583-CZ.3-AH.7.57 — extremalidade de covers mínimos sob conectividade

**Data:** 16/12/2026  
**Estado:** CENSO EXATO REPRODUZÍVEL ATÉ 3×3; EXTREMALIDADE GERAL EM ABERTO; CI PENDENTE.

## 1. Pergunta

Para um grafo bipartido simples conectado (G=(L,R,E)), sem vértices isolados, com (|L|=m), (|R|=n), determinar
\[
M(m,n)=\max_G \mu(G),\qquad
\mu(G)=|\operatorname{MVC}(G)|.
\]
AH.7.56 fornece o limite universal (2^{\min(m,n)}), mas não decide o máximo sob conectividade.

## 2. Censo exaustivo

Enumeraram-se todas as matrizes binárias (m\times n) não nulas, filtrando as que representam grafos conectados e sem isolados. Para cada grafo, os subconjuntos de vértices foram examinados exatamente; um cover foi mantido se cobre todas as arestas e nenhum subconjunto próprio também cobre.

| (m,n) | Grafos conectados | (M(m,n)) observado |
|---|---:|---:|
| 1,1 | 1 | 2 |
| 1,2 | 1 | 2 |
| 1,3 | 1 | 2 |
| 2,2 | 5 | 3 |
| 2,3 | 19 | 4 |
| 3,2 | 19 | 4 |
| 3,3 | 205 | 5 |

Total: 251 grafos rotulados conectados, sem isolados, nas dimensões acima.

O enumerador também registra, por dimensão, a quantidade de grafos maximizadores e um testemunho explícito com suas listas de covers mínimos. O censo é exato dentro do domínio finito declarado.

## 3. Testemunhos

- (K_{1,n}): (mu=2), com os dois covers mínimos (L) e (R).
- (P_4), visto como bipartido (2\times2): (mu=3). É um testemunho para (M(2,2)=3).
- Para (3\times3), o grafo com arestas (l_0r_0,l_0r_1,l_0r_2,l_1r_1,l_2r_0) tem (mu=5), atingindo o máximo observado.
- Para (2\times3), o grafo com arestas (l_0r_0,l_0r_2,l_1r_0,l_1r_1) tem (mu=4).

Os testemunhos mostram que conectividade não força (mu=2), mas a enumeração não identifica ainda uma família extremal geral.

## 4. Critério estrutural para a enumeração

Cada cover mínimo é unicamente determinado por (A=X\cap L), com
\[
X=A\cup N(L\setminus A).
\]
Para que o conjunto assim definido seja mínimo por inclusão, cada (a\in A) deve possuir um vizinho privado relativamente a (L\setminus A):
\[
N(a)\setminus N(L\setminus A)\ne\varnothing.
\]
A condição é necessária e suficiente: os vértices de (N(L\setminus A)) são essenciais pelas arestas incidentes a (L\setminus A), e cada (a\in A) é essencial precisamente quando possui um vizinho não coberto por outro vértice de (L\setminus A). Esse critério dá uma representação por subconjuntos do lado esquerdo e orienta futuros limites.

## 5. Conjectura exploratória, não homologada

Os dados sugerem procurar uma expressão para (M(m,n)) em função de (m,n), mas as poucas dimensões examinadas não justificam extrapolação. Em particular, não se declara que (M(m,n)=m+n-1), nem que (M(m,n)=2^{\min(m,n)}), nem outra fórmula. As dimensões com lado 4 e a classificação estrutural dos maximizadores continuam abertas.

## 6. Limites e próximos passos

- O censo trata grafos simples rotulados com bipartição ordenada fixa; não é classificação até isomorfismo.
- O cálculo exato para dimensões pequenas não substitui demonstração geral.
- Próxima etapa: obter uma fórmula/limite superior estrutural usando conectividade e o critério de vizinho privado; procurar construções inferiores para (M(m,n)); depois estender a enumeração com certificados canônicos e auditoria de isomorfismo.
- König continua controlando o tamanho de cada cover mínimo, não a quantidade deles.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_57_extremal_cover_count.py`
- `scripts/tests/test_stage583cz3ah7_57_extremal_cover_count.py`
- `.github/workflows/verify-stage583cz3ah7-57.yml`
- certificado de enumeração produzido em `artifacts/ah757-extremal-cover-count.json`

**Não homologada até que uma execução de CI e seu artefato sejam inspecionados.**
