# Lema da validade de troca de aresta em árvore geradora

## Enunciado

Seja (T=(V,F)) uma árvore geradora de um grafo (G=(V,E)). Para (f\in F), a remoção de (f) produz exatamente duas componentes conexas (A) e (B). Para uma aresta (g\in E\setminus F), defina
[
T'=T-f+g.
]
Então:
[
\boxed{T'\text{ é árvore geradora}\iff g\text{ tem uma ponta em }A\text{ e outra em }B.}
]

## Demonstração

Como (T) é árvore, (T-f) tem exatamente duas componentes (A,B). Se (g) cruza o corte (A|B), sua adição reconecta as componentes. O grafo (T') é conexo e possui (|V|-1) arestas; portanto é árvore.

Reciprocamente, se (g) não cruza (A|B), suas duas pontas pertencem à mesma componente de (T-f). A outra componente permanece desconectada em (T'). Logo (T') não é árvore geradora. (square)

## Consequência para a auditoria AH.477

Ao decompor (T-\{e,f\}) em três componentes (U,W,B), uma candidata (T-f+g) só é uma troca válida se (g) reconectar os dois lados do corte de (T-f). A condição “(g) liga algum fragmento a (B)” isoladamente não basta: é necessário que o fragmento ligado por (g) seja o lado oposto à componente que já contém a aresta retida (e).

## Escopo

Este é o critério elementar de troca de aresta em árvores geradoras. Ele é uma propriedade de grafos e não um invariante de nó ou enlace.
