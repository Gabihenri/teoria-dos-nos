# Etapa 332 — Simetria geométrica de ordem três — 15/12/2026

## Objetivo

Obter uma expressão explícita, na base semissimplicial reduzida, para a simetria cíclica que permuta as três componentes. A Etapa 331 garante a realização geométrica por Mostow–Prasad; aqui construímos o automorfismo de ordem três que a determina algebricamente.

## Construção

Seja \(\phi\) o isomorfismo da Etapa 329 e \(\psi=\phi^{-1}\). Seja \(\tau\) a permutação cíclica dos meridianos de Wirtinger:

[
\tau(m_1)=m_2,\qquad
\tau(m_2)=m_3,\qquad
\tau(m_3)=m_1.
]

Definimos

[
\sigma=\psi\circ\tau\circ\phi.
]

A expressão explícita nos três geradores de Tietze é:

[
\boxed{
\begin{aligned}
\sigma(g_{68})&=g_{68}^{-1}g_{665}g_{668},\\
\sigma(g_{665})&=g_{68}^{-1}g_{665},\\
\sigma(g_{668})&=g_{665}^{-1}.
\end{aligned}}
]

O verificador calcula as composições no grupo livre e obtém:

[
\sigma^3(g_{68})=g_{68},\qquad
\sigma^3(g_{665})=g_{665},\qquad
\sigma^3(g_{668})=g_{668}.
]

Portanto, \(\sigma\) tem ordem exatamente três. A ordem não é 1 porque sua ação periférica permuta três subgrupos de cúspide distintos.

## Órbita periférica

O meridiano da cúspide percorre:

[
g_{665}
\xrightarrow{\sigma}
g_{68}^{-1}g_{665}
\xrightarrow{\sigma}
g_{668}^{-1}
\xrightarrow{\sigma}
g_{665}.
]

Sob o isomorfismo \(\phi\) da Etapa 329, essa órbita corresponde exatamente a:

[
m_1\longmapsto m_2\longmapsto m_3\longmapsto m_1.
]

As palavras longitudinais também são transportadas ciclicamente e vão para \(\lambda_1^{-1},\lambda_2^{-1},\lambda_3^{-1}\), respectivamente.

## Realização geométrica

Pela Etapa 331, o automorfismo externo de \(\sigma\) é induzido por uma isometria do complemento hiperbólico dos Borromeanos. Como \(\sigma\) tem ordem três e permuta as três cúspides, a isometria correspondente tem ordem exatamente três.

A CI [49487002937](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49487002937) concluiu com sucesso.

Certificado: `certificados/borromean_stage332_order_three_geometric_symmetry.json`.
Verificador: `scripts/borromean_stage332_order_three_geometric_symmetry.py`.

## Por que a simetria não é simplicial na triangulação atual

A enumeração exaustiva da Etapa 297 encontrou oito automorfismos combinatórios do complexo de oito tetraedros. Todos fixam a cúspide *knot-strand* de 24 triângulos. Já \(\sigma\) leva essa cúspide, por sua marcação periférica, às outras duas cúspides.

Logo, a isometria de ordem três não é um automorfismo simplicial da triangulação de oito tetraedros atualmente utilizada. Isso não contradiz Mostow–Prasad: a triangulação escolhida não precisa ser invariante por toda isometria do manifold.

## Conclusão e próximo passo

Temos agora uma descrição algébrica exata da simetria geométrica de ordem três. A existência da isometria está provada, mas ainda não temos uma realização combinatória no complexo de oito tetraedros.

Etapa 333: procurar uma triangulação comum ou uma sequência certificada de movimentos de Pachner que torne a simetria simplicial. O objetivo é encontrar um representante combinatório verificável da isometria, sem afirmar que ele já existe na triangulação atual.
