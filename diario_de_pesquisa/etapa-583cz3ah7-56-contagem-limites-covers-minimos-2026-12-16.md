# Etapa 583-CZ.3-AH.7.56 — contagem e limites dos covers mínimos

**Data:** 16/12/2026  
**Estado:** LIMITES PROVADOS E IMPLEMENTADOS; ENUMERAÇÃO EXAUSTIVA CONFIGURADA; HOMOLOGAÇÃO PENDENTE DE CI.

## 1. Objeto de contagem

Para um grafo bipartido finito G=(L,R,E), sem vértices isolados, seja
\[
\mu(G)=|\operatorname{MVC}(G)|,
\]
o número de vertex covers mínimos por inclusão. Na construção de AH.7.55, a multiplicidade de hiperarestas no segundo blocker é exatamente \(\mu(G)\). Definimos a ambiguidade em bits por
\[
A(G)=\log_2\mu(G).
\]
Essa grandeza é uma medida informacional descritiva da multiplicidade, não uma entropia probabilística.

## 2. Limites universais

Para lados não vazios:
\[
\boxed{2\leq\mu(G)\leq 2^{\min(|L|,|R|)}.}
\]

Limite inferior: L e R são vertex covers. Ambos são mínimos por inclusão porque não há vértices isolados: remover um vértice de L deixa descoberta alguma aresta incidente a ele; analogamente para R.

Limite superior: cada cover mínimo X é determinado por A=X∩L. Necessariamente
\[
X\cap R=N(L\setminus A).
\]
Com efeito, todos os vizinhos de L\\A precisam estar em X∩R para cobrir as arestas que partem de L\\A. Reciprocamente, qualquer vértice de X∩R que não pertença a N(L\\A) é redundante: todas as suas arestas têm extremidade esquerda em A, já coberta. Isso contradiz a minimalidade. Logo a aplicação X↦X∩L é injetiva e μ(G)≤2^{|L|}. Por simetria, μ(G)≤2^{|R|}.

Para G conectado e incompleto, AH.7.55 fornece o refinamento:
\[
\mu(G)\geq3.
\]

## 3. Componentes conexas

Se G tem componentes conexas G_1,...,G_k e nenhum vértice isolado, então
\[
\boxed{\mu(G)=\prod_{i=1}^k\mu(G_i).}
\]
Um conjunto é cover mínimo global exatamente quando sua restrição a cada componente é um cover mínimo daquela componente. A escolha é independente entre componentes; daí o produto.

Em consequência:
\[
A(G)=\sum_i A(G_i).
\]
A ambiguidade em bits é aditiva sob união disjunta.

## 4. Relação com König

O teorema de König fornece
\[
\tau(G)=\nu(G),
\]
onde τ(G) é a cardinalidade mínima de um vertex cover e ν(G) é o tamanho de um emparelhamento máximo. Isso controla o tamanho do menor cover, não a quantidade μ(G) de covers mínimos por inclusão. São invariantes distintos: uma estrela K_{1,3} tem τ=ν=1, mas dois covers mínimos ({centro} e {três folhas}). Portanto, não se deve inferir μ(G) diretamente de ν(G).

O verificador calcula ambos independentemente: enumera covers mínimos para obter τ e μ, e usa caminho aumentante para calcular ν; compara τ=ν como auditoria computacional de König.

## 5. Exemplos

- K_{m,n}: μ=2 e A=1 bit.
- Estrela K_{1,n}: μ=2, embora o lado grande tenha n vértices.
- Duas arestas disjuntas: μ=4, produto 2×2; exemplo desconexo.
- Para qualquer grafo bipartido conectado incompleto sem isolados: μ≥3.

## 6. Implementação e testes

Script:
- enumera covers mínimos por inclusão;
- calcula emparelhamento máximo por caminhos aumentantes;
- verifica König comparando ν com τ;
- verifica limites inferior e superior;
- decompõe em componentes e verifica a regra do produto;
- calcula A(G)=log₂ μ(G);
- enumera exaustivamente grafos bipartidos conectados sem isolados até 3×3.

Testes incluem K4,4, caminho P4, estrela, grafo desconexo com produto 2×2, König, isolados e limite superior.

Arquivos:
- scripts/analyze_stage583cz3ah7_56_cover_count_bounds.py
- scripts/tests/test_stage583cz3ah7_56_cover_count_bounds.py
- .github/workflows/verify-stage583cz3ah7-56.yml

## 7. Limites e cautelas

O limite 2^{min(m,n)} é universal, mas não foi afirmado como atingível para toda classe conectada nem como ótimo sob conectividade. A enumeração até 3×3 é evidência computacional finita, não prova geral. A relação de König não determina a contagem de covers mínimos.

## Próxima questão

AH.7.57 deve investigar limites mais fortes sob conectividade e estrutura do grafo: extremalidade de μ(G) para lados fixos, exemplos que atinjam limites, e influência de graus, folhas, emparelhamentos e decomposições. Separar rigorosamente afirmações provadas de conjecturas numéricas.
