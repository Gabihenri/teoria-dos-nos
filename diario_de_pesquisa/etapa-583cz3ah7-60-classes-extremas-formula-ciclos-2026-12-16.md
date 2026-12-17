# Etapa 583-CZ.3-AH.7.60 — classes de isomorfismo dos extremos e fórmula dos ciclos

**Data:** 16/12/2026  
**Estado:** CLASSIFICAÇÃO COMPUTACIONAL FINITA REFINADA; FÓRMULA DE CICLOS DEMONSTRADA; CI PENDENTE.

## 1. Classificação dos maximizadores 3×3

O censo integral de todos os grafos bipartidos simples rotulados, conectados e sem isolados, com lados fixos de tamanho três, encontra máximo \(\mu=5\), com 78 realizações rotuladas. Sob isomorfismos que preservam a bipartição, os maximizadores se dividem em quatro classes, com multiplicidades:
\[
18,\quad18,\quad36,\quad6.
\]
As quatro classes canônicas e suas listas de arestas são preservadas no certificado JSON gerado pelo script. A classificação é exaustiva para 3×3, não uma afirmação para dimensões maiores.

## 2. Unicidade da classe extremal 4×4

A enumeração de todos os 36.317 grafos admissíveis de 4×4 encontra 72 maximizadores. A canonização sob \(S_4\times S_4\) reduz os 72 a uma classe de isomorfismo. O representante canônico tem grau dois em todos os vértices; conectividade implica que é \(C_8\). Logo, todos os maximizadores de 4×4 são isomorfos a \(C_8\).

## 3. Fórmula exata para ciclos

Em \(C_n\), covers mínimos por inclusão são complementos de conjuntos independentes maximais. Um conjunto independente maximal com \(k\) vértices escolhidos determina \(k\) intervalos cíclicos entre escolhidos consecutivos. Cada intervalo contém um ou dois vértices não escolhidos, isto é, tem comprimento 2 ou 3 em arestas. Se \(j=n-2k\) intervalos têm comprimento 3, os outros \(k-j\) têm comprimento 2. Necessariamente
\[
\lceil n/3\rceil\le k\le\lfloor n/2\rfloor.
\]
Há \(\binom{k}{n-2k}\) vetores de comprimentos, e a contagem com um vértice escolhido distinguido dá
\[
k\,I_k=n\binom{k}{n-2k},
\]
onde \(I_k\) é o número de conjuntos independentes maximais com k elementos. Portanto
\[
\boxed{\mu(C_n)=\sum_{k=\lceil n/3\rceil}^{\lfloor n/2\rfloor}
\frac{n}{k}\binom{k}{n-2k}.}
\]
Para \(n=2m\), isto fornece uma família admissível para o problema quadrado:
\[
M(m,m)\ge\mu(C_{2m}).
\]
Primeiros valores: \(2,5,10,17,29,51,90,158,277\) para \(C_4,C_6,\ldots,C_{20}\).

## 4. Auditoria independente

O script compara a fórmula fechada com enumeração direta de todos os subconjuntos de vértices de \(C_n\), para n par de 4 a 20. Também canoniza todos os maximizadores de 3×3 e 4×4 sob permutações independentes dos lados. O teste direto é uma auditoria computacional; a prova da fórmula é combinatória.

## 5. Arquivos

- `scripts/analyze_stage583cz3ah7_60_cycle_extremizers.py`
- `scripts/tests/test_stage583cz3ah7_60_cycle_extremizers.py`
- `.github/workflows/verify-stage583cz3ah7-60.yml`
- certificado: `artifacts/ah760-cycle-extremizers.json`

**Limite da conclusão:** não se provou que \(C_{2m}\) maximize \(\mu\) para todo m. A conjectura de extremalidade dos ciclos permanece aberta.
