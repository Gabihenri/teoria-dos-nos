# AH.7.504 — ação de S3 e histograma das três fronteiras

## Configuração
Uma testemunha válida é ((T;e,f,g)): (T) é árvore geradora, (e,f\in T), (e\ne f), (g\notin T), e (T-f+g) é árvore. Na decomposição (U,W,B), as arestas ligam (e:U-B), (f:U-W), (g:W-B).

Defina a assinatura
[
(a,b,c,u)=(|e\cap f|,|e\cap g|,|f\cap g|,|e\cup f\cup g|)
]
e as três contagens de fronteira
[
x=E(W,B),\quad y=E(U,W),\quad z=E(U,B),
]
em que (E(A,B)) conta arestas do grafo entre os conjuntos.

## Dois mapas sobre testemunhas válidas

**Reversão (R):**
[
(T;e,f,g)\mapsto(T-f+g;e,g,f).
]
A árvore nova contém (e,g), e (f) cruza o corte ao remover (g); portanto a imagem é testemunha válida. O mapa é involutivo. As componentes orientadas tornam-se (U'=B,W'=W,B'=U), dando
[
(a,b,c)\mapsto(b,a,c),\qquad(x,y,z)\mapsto(y,x,z).
]

**Rotação (C):**
[
(T;e,f,g)\mapsto(T-f+g;g,e,f).
]
A árvore nova contém (g,e), e (f) cruza o corte ao remover (e); portanto a imagem é válida. Aplicar (C) três vezes retorna à testemunha inicial. As componentes tornam-se (U'=B,W'=U,B'=W), logo
[
(a,b,c)\mapsto(b,c,a),\qquad(x,y,z)\mapsto(y,z,x).
]

A transposição (R) e o ciclo (C) geram (S_3). Consequentemente, as oito assinaturas se agrupam em quatro órbitas determinadas pelo peso (a+b+c), e os histogramas tridimensionais são covariantes sob as mesmas permutações de coordenadas. A igualdade dos totais AH.503 decorre dessa bijeção, não é apenas uma coincidência numérica.

## Verificação computacional
O verificador constrói (H_{(a,b,c,u)}(x,y,z)) para todas as 828.696 trocas válidas e confere exatamente as oito identidades de reversão e as oito identidades cíclicas. Também verifica os totais por peso.

## Limites
A prova é combinatória para o conjunto de trocas em árvores geradoras e para o grafo auxiliar fixado. Não é invariante topológico de nós ou links. A covariância não afirma que cada histograma seja simétrico individualmente; relaciona histogramas de classes distintas.
