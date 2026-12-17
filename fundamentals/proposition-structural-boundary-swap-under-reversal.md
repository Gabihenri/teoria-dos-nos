# Proposição — troca estrutural das fronteiras sob reversão de uma troca de árvore

## Configuração

Seja (T) uma árvore geradora e sejam (e,fin T), (e
e f), com (g
otin T), tais que
[
T'=T-f+g
]
também seja árvore geradora. Suponha que, ao remover (e) e (f) de (T), as três componentes sejam (U,W,B), orientadas de modo que (e) ligue (U) a (B) e (g) ligue (W) a (B). A validade da troca implica que (f) liga (U) a (W).

Defina
[
X=|E(W,B)|,qquad Y=|E(U,W)|,
]
onde (E(A,C)) denota as arestas do grafo auxiliar com uma extremidade em cada conjunto.

## Enunciado

Na troca reversa
[
(T';e,g,f),
]
a orientação canônica das três componentes é
[
(U',W',B')=(B,W,U).
]
Consequentemente,
[
oxed{X'=Y,qquad Y'=X.}
]

## Demonstração

Em (T'), a aresta (g) substitui (f). Ao remover (e) e (g) de (T'), as componentes continuam sendo exatamente (U,W,B): as arestas removidas são (e), que ligava (U) a (B), e (g), que liga (W) a (B).

Na orientação reversa, a aresta retida (e) deve ligar (U') a (B'), e a aresta inserida (f) deve ligar (W') a (B'). Como (e) liga (U) a (B) e (f) liga (U) a (W), a escolha que satisfaz ambas as condições é
[
U'=B,quad W'=W,quad B'=U.
]
Assim,
[
X'=|E(W',B')|=|E(W,U)|=Y,
]
e
[
Y'=|E(U',W')|=|E(B,W)|=X.
]
Portanto, a reversão troca as duas contagens de fronteira, sem depender de valores numéricos ou de enumeração de momentos. (square)

## Consequências

Para todos inteiros (p,qge0),
[
S_{s^*}(p,q)=S_s(q,p),
]
sempre que a assinatura reversa é (s^*=(b,a,c,u)). Em uma classe auto-reversa, segue (S_s(p,q)=S_s(q,p)).

A identidade vale para qualquer grau total, não apenas para os graus 2, 4, 6 e 8 previamente auditados, desde que a mesma definição de fronteiras e orientação seja mantida.

## Escopo

A proposição trata da reversão de trocas válidas de árvores geradoras no grafo auxiliar. Não é invariante de nó ou enlace, nem afirmação probabilística.
