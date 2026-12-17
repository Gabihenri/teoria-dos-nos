# AH.7.500 — estrutura das oito classes de incidência

## Configuração geométrica discreta

Na decomposição usada no censo AH.494, os vértices se particionam em três componentes disjuntas (U,W,B). As três arestas relevantes têm tipos fixos:

- aresta retida (e): liga (U) a (B);
- aresta removida (f): liga (U) a (W);
- aresta inserida (g): liga (W) a (B).

Defina
[
\alpha=|e\cap f|,\qquad
\beta=|e\cap g|,\qquad
\gamma=|f\cap g|.
]
Como cada aresta liga um par específico de componentes disjuntas e as arestas são distintas, cada interseção é vazia ou consiste em exatamente um vértice. Portanto
[
\alpha,\beta,\gamma\in\{0,1\}.
]
As coincidências ocorrem em componentes diferentes: (alpha) em (U), (eta) em (B), (gamma) em (W). Não há uma interseção tripla num mesmo vértice. Assim, partindo de seis incidências de extremidades,
[
|e\cup f\cup g|=6-\alpha-\beta-\gamma.
]
A assinatura é, portanto,
[
(\alpha,\beta,\gamma,6-\alpha-\beta-\gamma).
]
Há exatamente (2^3=8) padrões estruturais possíveis.

## Reversão

A reversão da troca mantém a aresta retida e permuta os papéis de removida e inserida. Logo,
[
(\alpha,\beta,\gamma,u)\longmapsto
(\beta,\alpha,\gamma,u).
]
Há quatro classes fixas ((\alpha=\beta)) e quatro classes organizadas em dois pares ((\alpha\ne\beta)).

A reversão também troca as coordenadas do histograma de fronteiras:
[
H_{(\beta,\alpha,\gamma,u)}(y,x)
=H_{(\alpha,\beta,\gamma,u)}(x,y).
]
O verificador testa essa igualdade exatamente no censo finito AH.494.

## Verificação computacional

O verificador reconstrói o censo original por meio do construtor AH.494, exige que as oito assinaturas teóricas ocorram, compara cada histograma com o transposto da classe reversa e confere a soma global de 828.696 trocas.

## Escopo

A classificação das assinaturas decorre analiticamente da partição (U,W,B) e dos tipos de aresta. A presença de todas as oito classes e a igualdade dos histogramas são verificadas computacionalmente no censo especificado. Trata-se de estrutura auxiliar de trocas em árvores geradoras, não de invariante topológico de nós ou links.
