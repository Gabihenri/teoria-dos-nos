# Etapa 520 — injetividade do subgrupo periférico do trevo — 15/12/2026

## Objetivo

Demonstrar que a inclusão da fronteira toroidal do exterior do trevo induz uma injeção
[
\pi_1(\partial E)\longrightarrow\pi_1(E),
]
usando a apresentação do grupo, o quociente pelo centro e formas normais de produtos livres.

## Dados periféricos

Usamos
[
G=\langle a,b\mid a^2=b^3=h\rangle,
qquad h=a^2=b^3,
]
com (h) central. Na convenção periférica adotada,
[
\mu=ab^{-1},\qquad \lambda=h\mu^{-6}.
]
A abelianização é (H_1(E;\mathbb Z)\cong\mathbb Z), com
[
[a]=3t,\quad [b]=2t,\quad [\mu]=t,\quad [h]=6t,\quad [\lambda]=0.
]

A identificação de (mu) como meridiano é a escolha padrão compatível com a apresentação de Seifert do toro-nó ((2,3)). A longitude (lambda) é a curva periférica de classe homológica nula que comuta com (mu).

## Independência de (mu) e (h)

Considere o quociente pelo subgrupo central da fibra:
[
G/\langle h\rangle\cong C_2*C_3.
]
A imagem de (mu=ab^{-1}) é
[
\bar\mu=AB^{-1}=AB^2,
]
onde (A) tem ordem 2 e (B) ordem 3. Essa palavra é ciclicamente reduzida e tem comprimento 2. Pelo teorema da forma normal de produtos livres, toda potência não nula de uma palavra ciclicamente reduzida de comprimento positivo continua não trivial. Logo (ar\mu) tem ordem infinita.

Suponha agora que
[
\mu^r h^s=1.
]
Passando ao quociente por (langle hangle), obtemos (ar\mu^r=1). Como (ar\mu) tem ordem infinita, (r=0). Resta (h^s=1). Mas ([h]=6t) em (H_1(E;\mathbb Z)\cong\mathbb Z), portanto (h) tem ordem infinita e (s=0).

Concluímos que não há relação não trivial entre (mu) e (h):
[
\langle\mu,h\rangle\cong\mathbb Z^2.
]

## Troca para a base meridiano-longitude

Como
[
\lambda=h\mu^{-6},
]
temos
[
\langle\mu,\lambda\rangle=\langle\mu,h\rangle.
]
A mudança de coordenadas entre as bases ((\mu,h)) e ((\mu,\lambda)) é unimodular, com determinante (+1). Portanto,
[
\boxed{\langle\mu,\lambda\rangle\cong\mathbb Z^2.}
]

A fronteira (partial E) é um toro e sua classe fundamental tem grupo
[
\pi_1(\partial E)\cong\mathbb Z^2,
]
gerado pelo meridiano e pela longitude. Como suas imagens em (G) são independentes, a aplicação induzida pela inclusão é injetiva.

## Interpretação topológica

A injetividade mostra que o toro de fronteira é π₁-injetivo no exterior do trevo; em particular, não há compressão do toro de fronteira. A demonstração algébrica acima usa a apresentação do grupo e o teorema de formas normais, não apenas uma checagem numérica.

## Verificador

`scripts/trefoil_peripheral_injectivity_stage520.py` testa:
- redução de palavras em (C_2*C_3);
- não trivialidade de potências da imagem meridiana em uma faixa de expoentes;
- classe homológica não nula da fibra;
- unimodularidade da troca de base periférica.

Os testes finitos são verificações computacionais auxiliares. A conclusão para todos os expoentes decorre do argumento geral por formas normais apresentado acima.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, grupo e sistema periférico de nós toroidais.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, grupos de nós e toro de fronteira.
- J. Hempel, *3-Manifolds*, π₁-injetividade e incompressibilidade de superfícies.

Referências preliminares; edição, páginas e convenções devem ser conferidas antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
