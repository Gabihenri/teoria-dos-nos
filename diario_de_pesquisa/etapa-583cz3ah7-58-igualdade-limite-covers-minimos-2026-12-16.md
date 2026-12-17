# Etapa 583-CZ.3-AH.7.58 — caracterização da igualdade no limite de covers mínimos

**Data:** 16/12/2026  
**Estado:** TEOREMA PROVADO; VERIFICAÇÃO COMPUTACIONAL REPRODUZÍVEL; CI PENDENTE.

## 1. Teorema da igualdade

Seja (G=(L,R,E)) bipartido finito, conectado e sem isolados, com (1\le m=|L|\le n=|R|). Denote por (mu(G)) o número de covers mínimos por inclusão. Então:
\[
\mu(G)=2^m
\quad\Longleftrightarrow\quad
\text{todo }l\in L\text{ possui um vizinho }r\in R\text{ com }N(r)=\{l\}.
\]
Em outras palavras, cada vértice do lado menor possui uma folha privada no lado maior.

### Prova

Cada cover mínimo (X) é determinado unicamente por (A=X\cap L\subseteq L), pois
\[
X=A\cup N(L\setminus A).
\]
Logo (mu(G)\le 2^m).

Suponha (mu(G)=2^m). A aplicação injetiva dos covers mínimos em (2^L) é então sobrejetiva. Em particular, para cada (l\in L), o subconjunto (A=\{l\}) deve corresponder a um cover mínimo. A minimalidade exige que (l) tenha um vizinho privado fora de (N(L\setminus\{l\})), isto é, algum (r) adjacente a (l) e a nenhum outro vértice de L. Portanto (N(r)=\{l\}).

Reciprocamente, suponha que cada (l\in L) tenha uma folha privada (r_l). Para qualquer (A\subseteq L), defina
\[
X_A=A\cup N(L\setminus A).
\]
Esse conjunto cobre todas as arestas. Cada vértice (r\in N(L\setminus A)) é essencial porque tem um vizinho em (L\setminus A), que não pertence a (X_A). Cada (l\in A) é essencial porque sua folha privada (r_l) não pertence a (N(L\setminus A)). Logo (X_A) é mínimo por inclusão. Os (2^m) subconjuntos A produzem covers distintos, e portanto (mu(G)=2^m). QED.

## 2. Consequência extremal para lados desiguais

Se (n>m), a construção seguinte é conectada e atinge o limite:
- um vértice central (r_0\in R) adjacente a todos os (l_i\in L);
- uma folha privada (r_i) adjacente apenas a cada (l_i);
- os (n-m-1) vértices restantes de R são folhas adicionais ligadas a (l_1).

Assim,
\[
\boxed{M(m,n)=2^m\quad(n>m).}
\]
Por simetria, para quaisquer lados desiguais, (M(m,n)=2^{\min(m,n)}).

## 3. Consequência para o caso quadrado

Se (m=n\ge2), a igualdade (\mu(G)=2^m) exigiria m folhas privadas distintas no lado R, uma para cada vértice de L. Como R tem exatamente m vértices, todos seriam folhas e o grafo seria um emparelhamento perfeito, desconexo para (m\ge2). Logo:
\[
\boxed{M(m,m)\le2^m-1\quad(m\ge2).}
\]
O caso (m=n=1) é exceção trivial: (K_{1,1}) é conectado e (mu=2).

O limite quadrado acima é estrito, mas não é conhecido como ótimo. Os censos anteriores encontraram (M(2,2)=3), (M(3,3)=5) e (M(4,4)=10). A determinação de (M(m,m)) permanece aberta.

## 4. Verificação computacional

O verificador:
- enumera grafos bipartidos rotulados conectados sem isolados em dimensões pequenas;
- calcula (mu(G)) por enumeração exata dos subconjuntos;
- verifica a equivalência entre igualdade no limite e a existência de folha privada para cada vértice do lado menor;
- constrói exemplos conectados com (n>m) e confirma (mu=2^m).

A verificação finita serve como auditoria da implementação, não como substituta da prova acima.

## 5. Arquivos

- `scripts/analyze_stage583cz3ah7_58_equality_case.py`
- `scripts/tests/test_stage583cz3ah7_58_equality_case.py`
- `.github/workflows/verify-stage583cz3ah7-58.yml`
- certificado: `artifacts/ah758-equality-case.json`

**Conclusão:** a extremalidade para lados desiguais está resolvida. O problema residual concentra-se em grafos bipartidos conectados com lados de mesma cardinalidade.
