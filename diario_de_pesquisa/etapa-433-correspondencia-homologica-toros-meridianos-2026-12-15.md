# Etapa 433 — correspondência homológica entre toros de fronteira e meridianos de Wirtinger — 15/12/2026

## Pergunta

As três componentes combinatórias da fronteira podem ser associadas aos rótulos (m_1,m_2,m_3) da apresentação de Wirtinger sem supor uma correspondência pela ordem dos índices?

## Método exato

A apresentação semissimplicial de \(\pi_1\) registra os geradores (g_i) como laços baseados associados às arestas fora da árvore geradora. O verificador reconstrói os laços (g_{68},g_{665},g_{668}) a partir da árvore e converte suas cadeias de arestas para as coordenadas integrais de (H_1(M;\mathbb Z)) da Etapa 431.

A Etapa 329 fornece o isomorfismo de Nielsen:
[
g_{68}\mapsto m_1m_2^{-1},\qquad
g_{665}\mapsto m_1,\qquad
g_{668}\mapsto m_3^{-1}.
]
Logo, em homologia:
[
[m_1]=[g_{665}],\quad
[m_2]=[g_{665}]-[g_{68}],\quad
[m_3]=-[g_{668}].
]

## Resultado verificado

GitHub Actions [run 49529664209](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49529664209), job `verify-stage433`: **success**.

Coordenadas dos três laços na base integral da Etapa 431:
[
[g_{68}]=(-2,1,0),\quad
[g_{665}]=(-1,0,0),\quad
[g_{668}]=(0,0,-1).
]

Assim, as colunas meridianas são:
[
[m_1]=(-1,0,0),\
[m_2]=(1,-1,0),\
[m_3]=(0,0,1).
]
A matriz dessas três colunas tem determinante (+1). Portanto, os três meridianos formam uma base integral de (H_1(M;\mathbb Z)).

Comparando os geradores das imagens de fronteira calculados na Etapa 431 com essa base, obtemos:

| Componente combinatório da fronteira | Gerador da imagem em coordenadas meridianas | Correspondência |
|---|---|---|
| 1 | ((0,-1,0)) | (-m_2) |
| 2 | ((-1,0,0)) | (-m_1) |
| 3 | ((0,0,1)) | (+m_3) |

Cada linha-imagem é exatamente um dos três meridianos, a menos de sinal, e a correspondência é bijetiva:
[
T_1\leftrightarrow m_2,\qquad
T_2\leftrightarrow m_1,\qquad
T_3\leftrightarrow m_3.
]

Isso corrige qualquer tentação de identificar os toros pelos seus índices: a associação efetiva é (1\mapsto2, 2\mapsto1, 3\mapsto3).

## Consequência para os ciclos da Etapa 432

A Etapa 432 já forneceu um gerador primitivo do núcleo de cada inclusão (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)). Com a correspondência desta etapa, esses três ciclos são candidatos homológicos às longitudes das componentes (2,1,3), respectivamente.

Para um toro periférico de um enlace em (S^3), o núcleo da inclusão em homologia é a direção longitudinal. Assim, sob a identificação do núcleo compacto com o exterior do enlace de Borromean, os ciclos encontrados determinam as classes de longitude até sinal.

## Limites que permanecem

- A convenção de orientação de cada toro e a interseção algébrica meridiano-longitude ainda não foram transportadas para fixar o sinal positivo de cada longitude.
- A correspondência é homológica e usa o isomorfismo algébrico de Nielsen da Etapa 329; não foi construído um homeomorfismo ambiente nem uma isotopia entre o diagrama e a triangulação.
- A conjugação periférica não abeliana, com caminhos-base explícitos para as componentes 2 e 3, ainda não foi demonstrada.

Portanto, o resultado identifica rigorosamente as três direções meridianas na homologia e associa os núcleos aos componentes corretos, mas não afirma uma igualdade de palavras periféricas não abelianas nem fixa os sinais das longitudes.

## Arquivos

- Verificador: `scripts/borromean_stage433_boundary_torus_meridian_matching.py`.
- Certificado: `certificados/borromean_stage433_boundary_torus_meridian_matching.json`.
- Workflow: `.github/workflows/borromean-stage433.yml`.

**Classificação:** correspondência homológica integral verificada; marcação geométrica orientada e conjugação periférica não abeliana completas permanecem em aberto.
