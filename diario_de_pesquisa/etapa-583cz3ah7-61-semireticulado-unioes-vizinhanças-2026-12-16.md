# Etapa 583-CZ.3-AH.7.61 — covers mínimos como semirreticulado de uniões

**Data:** 16/12/2026  
**Estado:** IDENTIDADE ESTRUTURAL DEMONSTRADA; AUDITORIA EXAUSTIVA ATÉ 3×3 IMPLEMENTADA; CI PENDENTE.

## 1. Teorema

Seja \(G=(L,R,E)\) um grafo bipartido finito. Para cada \(A\subseteq L\), defina
\[
X_A=A\cup N(L\setminus A).
\]
Todo cover mínimo por inclusão é desta forma, e a representação é única pelo conjunto \(A=X_A\cap L\).

A minimalidade de \(X_A\) equivale a:
\[
\forall a\in A,\quad
\exists r\in R:\ ar\in E\text{ e }N(r)\cap(L\setminus A)=\varnothing.
\]
Como \(N(r)\subseteq L\), isto é exatamente
\[
\forall a\in A,\quad
a\in N(r)\subseteq A\text{ para algum }r\in R.
\]
Tomando a união de todas as vizinhanças que estão contidas em A, obtemos A. Reciprocamente, se A é união de uma subfamília de \(\{N(r):r\in R\}\), cada elemento de A pertence a uma dessas vizinhanças, que é testemunha da minimalidade. O caso A vazio corresponde ao cover \(R\).

Logo:
\[
\boxed{\mu(G)=\left|\left\{\bigcup_{r\in T}N(r):T\subseteq R\right\}\right|.}
\]
A união para \(T=\varnothing\) é incluída.

## 2. Consequências

1. \(\mu(G)\) é o número de elementos distintos do semirreticulado de uniões gerado pelas vizinhanças do lado R.
2. Vértices de R com vizinhanças repetidas não aumentam diretamente o número de uniões distintas.
3. O problema extremal pode ser reformulado como maximizar a quantidade de uniões distintas de m subconjuntos de um conjunto de m elementos, sujeitos à conectividade e à ausência de elementos isolados no grafo de incidência.
4. Para \(C_{2m}\), as vizinhanças são pares consecutivos de um ciclo sobre L; a fórmula de AH.7.60 conta as uniões desses pares.

## 3. Auditoria computacional

O novo script calcula o semirreticulado por máscaras de bits e compara sua cardinalidade com a contagem independente por subconjuntos \(A\subseteq L\). A comparação exaustiva cobre todos os grafos bipartidos simples conectados e sem isolados para cada dimensão 1×1 até 3×3 (251 grafos ao todo).

A demonstração do teorema é geral e independente da enumeração. A enumeração serve como verificação da implementação.

## 4. Arquivos

- `scripts/analyze_stage583cz3ah7_61_union_semilattice.py`
- `scripts/tests/test_stage583cz3ah7_61_union_semilattice.py`
- `.github/workflows/verify-stage583cz3ah7-61.yml`
- certificado: `artifacts/ah761-union-semilattice.json`

## 5. Limite

A identidade não determina, por si só, o máximo quadrado. Ainda é necessário caracterizar famílias de m vizinhanças que geram o maior número possível de uniões distintas sob a restrição de incidência conectada. Não se afirma aqui que o ciclo seja extremal para todo m.
