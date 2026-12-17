# Etapa 583-CZ.3-AH.7.53 — teorema geral dos blockers de dois conjuntos com núcleo comum

**Data:** 16/12/2026  
**Estado:** TEOREMA GERAL FORMALIZADO; INSTÂNCIA AH.7.52 VERIFICADA POR ENUMERAÇÃO EXAUSTIVA; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Enunciado

Sejam \(L,R,C\) conjuntos finitos, não vazios e dois a dois disjuntos. Considere o hipergrafo com exatamente duas hiperarestas:
\[
S_1=L\cup C,\qquad S_2=R\cup C.
\]
Então a família de transversais mínimos por inclusão é
\[
\boxed{
b(\{S_1,S_2\})=
\{\{c\}:c\in C\}
\cup
\{\{l,r\}:l\in L,\ r\in R\}.
}
\]
Em particular,
\[
|b(\{S_1,S_2\})|=|C|+|L||R|.
\]
Os blockers unitários são exatamente os elementos do núcleo comum C; os demais são pares cruzados. O grafo formado pelos blockers de tamanho dois é \(K_{|L|,|R|}\).

## Prova

Seja \(T\) um transversal mínimo.

**Caso 1: \(T\cap C\neq\varnothing\).** Escolha \(c\in T\cap C\). Como \(c\in S_1\cap S_2\), o singleton \(\{c\}\) já intersecta ambas as hiperarestas. Pela minimalidade de T, necessariamente \(T=\{c\}\).

**Caso 2: \(T\cap C=\varnothing\).** Como \(T\) intersecta \(S_1=L\cup C\), existe \(l\in T\cap L\). Como intersecta \(S_2=R\cup C\), existe \(r\in T\cap R\). O par \(\{l,r\}\) é transversal. Pela minimalidade de T, não pode haver outros elementos e \(T=\{l,r\}\). Reciprocamente, todo par com \(l\in L,r\in R\) intersecta S1 e S2, enquanto nenhum dos seus singletons é transversal, pois L e R são disjuntos e não intersectam a outra hiperaresta. Logo é mínimo.

Os dois casos esgotam todos os transversais mínimos. A contagem decorre da disjunção: há |C| singletons e |L||R| pares distintos.

## Corolários de incidência

1. O grafo dos blockers de tamanho dois é o grafo bipartido completo \(K_{m,n}\), onde \(m=|L|\), \(n=|R|\).
2. Cada vértice de L tem grau n; cada vértice de R tem grau m.
3. Na matriz classe × blocker, cada coluna de tamanho dois contém exatamente um elemento de L e um de R; cada coluna singleton de C contém zero elementos dos dois lados. Assim, a relação de linhas
\[
\sum_{l\in L}r_l-\sum_{r\in R}r_r=0
\]
vale para quaisquer cardinalidades positivas m,n. Essa relação é distinta da igualdade dos graus: sua prova é coluna a coluna e não exige m=n.
4. Para a instância AH.7.52, m=n=4 e |C|=2, recuperando K4,4 e 18 blockers.

## Condições e fronteiras do enunciado

A hipótese de disjunção entre L, R e C é estrutural: garante que S1∩S2=C e que um par cruzado contém exatamente um elemento privado de cada hiperaresta. A não vacuidade evita casos degenerados que exigiriam enunciados separados. O teorema trata de exatamente duas hiperarestas; não se estende automaticamente a três ou mais conjuntos.

## Verificação computacional

O verificador genérico:
- valida não vacuidade e disjunção par a par;
- constrói a família analítica;
- enumera independentemente todos os subconjuntos do universo para obter os transversais mínimos;
- exige igualdade entre as duas famílias;
- produz certificado JSON com partição, hiperarestas, blockers, grafo e graus.

A suíte cobre a instância original (4,4,2), várias cardinalidades assimétricas, singleton do núcleo comum, exclusão de singleton privado, disjunção e não vacuidade.

Arquivos:
- scripts/analyze_stage583cz3ah7_53_general_two_edge_blocker_theorem.py
- scripts/tests/test_stage583cz3ah7_53_general_two_edge_blocker_theorem.py
- .github/workflows/verify-stage583cz3ah7-53.yml

## Limites

O teorema é uma afirmação combinatória geral para hipergrafos de exatamente duas hiperarestas com a decomposição indicada. Não afirma que famílias empíricas de sextuplos em outros limiares tenham essa forma, nem que a relação seja invariante topológico. A aplicação ao estudo permanece condicionada à verificação da origem dos dados e do CI.

## Próxima questão

AH.7.54 deve estudar a caracterização inversa: dadas as famílias de blockers com singletons C e pares formando K_{m,n}, sob quais condições se pode reconstruir que o hipergrafo original tem exatamente duas hiperarestas da forma \(L\cup C\), \(R\cup C\)? Essa reconstrução pode não ser única; será necessário caracterizar a informação perdida pelo operador blocker.
