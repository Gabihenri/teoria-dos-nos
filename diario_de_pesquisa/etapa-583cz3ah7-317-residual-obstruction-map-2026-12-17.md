# Etapa 583-CZ.3-AH.7.317 — mapa de obstruções residuais no grafo essencial

**Data:** 17/12/2026  
**Branch:** main  
**Base:** AH.7.316, testemunha exata 10×10.

## 1. Pergunta

A AH.7.316 encontrou:
\[
G_J^{\mathrm{ess}}=C_4\sqcup K_2.
\]
A questão desta etapa é explicar a desconexão por um invariante associado a cada vértice essencial.

## 2. Definição do conjunto descoberto

Fixe a união-alvo Z, a fatia externa J e o índice redundante i. Para cada vértice essencial K, escreva:
\[
A=K\setminus\{i\}.
\]
Defina o conjunto de elementos que ficam descobertos após retirar i:
\[
M(K)=Z\setminus\left(\bigcup_{j\in A}B_j\ \cup\ \bigcup_{j\in J}B_j\right).
\]

Como K é cobertura, temos:
\[
M(K)\subseteq B_i.
\]
Como K é essencial, a retirada de i destrói a cobertura, logo:
\[
\boxed{\varnothing\ne M(K)\subseteq B_i.}
\]
Chamaremos M(K) de **obstrução residual** do vértice K.

## 3. Lema de comparabilidade nas arestas

Se K e K' são adjacentes no grafo essencial, diferem por um único índice j distinto de i. Suponha, sem perda de generalidade, que:
\[
K'=K\cup\{j\}.
\]
Ao acrescentar B_j à cobertura sem i, os elementos descobertos só podem desaparecer:
\[
M(K')=M(K)\setminus B_j.
\]
Portanto:
\[
\boxed{M(K')\subseteq M(K).}
\]
No sentido inverso, a mesma conclusão dá a inclusão oposta. Assim, em qualquer aresta:
\[
\boxed{M(K)\subseteq M(K')\quad\text{ou}\quad M(K')\subseteq M(K).}
\]

**Lema demonstrado:** os rótulos residuais dos extremos de qualquer aresta são comparáveis pela inclusão.

Consequência: se a coleção de rótulos assumidos por todos os vértices essenciais forma uma antichain (nenhum par distinto é comparável), então cada componente conexa tem rótulo residual constante. Isso ocorre porque uma aresta não pode ligar rótulos distintos e incomparáveis.

## 4. Aplicação à testemunha AH.316

Dados fixos:
\[
Z=511,\quad J=128,\quad i=7.
\]
O grafo essencial tem vértices:
\[
\mathcal E_J=\{66,82,96,112,322,338\}.
\]

O cálculo exato de M(K) fornece:

| Vértice K | Obstrução M(K) |
|---:|---:|
| 66 | {2} |
| 82 | {2} |
| 322 | {2} |
| 338 | {2} |
| 96 | {7} |
| 112 | {7} |

As duas etiquetas são incomparáveis:
\[
\{2\}\not\subseteq\{7\},\qquad
\{7\}\not\subseteq\{2\}.
\]
Logo, não existe aresta entre as duas classes. E, como todos os vértices de cada componente têm a mesma etiqueta:
\[
\begin{aligned}
C_4&=\{66,82,322,338\},&M&=\{2\},\\
K_2&=\{96,112\},&M&=\{7\}.
\end{aligned}
\]

A desconexão não é apenas uma característica visual do hipercubo induzido: ela é certificada por duas obstruções residuais distintas e incomparáveis.

## 5. O que o resultado explica — e o que não explica

**Demonstrado:**
1. Todo vértice essencial possui obstrução residual não vazia contida em B_i.
2. Em cada aresta, as obstruções residuais são comparáveis por inclusão.
3. Quando todos os rótulos residuais formam uma antichain, cada componente tem rótulo constante.
4. Na testemunha AH.316, a antichain é {{2},{7}} e separa exatamente C4 e K2.

**Não demonstrado:**
- que todo grafo essencial desconexo admite uma rotulagem antichain;
- que componentes distintas sempre tenham rótulos residuais distintos;
- que a quantidade de componentes seja limitada por \(2^{|B_i|}\), por \(n_Z\) ou por outra função simples;
- que existam ou não exemplos com três ou mais componentes.

A relação de comparabilidade é uma restrição local. Ela não impede caminhos que passem por rótulos intermediários quando estes existem.

## 6. Verificação reproduzível

- scripts/verify_stage583cz3ah7_317_residual_obstruction_map.py
- scripts/tests/test_stage583cz3ah7_317_residual_obstruction_map.py
- .github/workflows/verify-stage583cz3ah7-317.yml

O verificador recalcula M(K) diretamente dos geradores, confirma a lista de arestas e verifica a comparabilidade dos rótulos em cada aresta, além da separação por antichain na testemunha.

## 7. Próxima etapa AH.7.318

1. Buscar famílias em que o conjunto de rótulos residuais contenha cadeias de inclusão com mais de um nível.
2. Procurar três ou mais componentes usando uma antichain de pelo menos três obstruções residuais.
3. Testar se é possível realizar r componentes com r obstruções mutuamente incomparáveis.
4. Comparar o tamanho da antichain com |B_i|, o número de vértices essenciais e n_Z.
5. Separar a restrição local provada da conjectura global sobre o número de componentes.

A conjectura principal e P≥D permanecem abertas.
