# Etapa 265 — Esqueleto da subdivisão plana da Figura 2.3(B) — 15/12/2026

## 1. Fonte e escopo

Inspecionada a Figura 2.3(B), p. 5, do artigo de Ibarra, Mathews e Purcell, *On Geometric Triangulations of Double Twist Knots*:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

O painel (B) é tratado como um desenvolvimento retangular da triangulação da cúspide da strand. Não se confunde esse desenvolvimento com o quociente toroidal.

## 2. Nomes para a grade

Denote por P_{i,j}, com i=0,1,2 e j=0,...,4, as posições da grade:
- i=0: linha superior;
- i=1: linha intermediária;
- i=2: linha inferior.

Isso dá 15 posições da grade horizontal/vertical. Na linha inferior, P_{2,1} e P_{2,3} não têm os marcadores vermelhos destacados na figura; continuam sendo encontros geométricos da grade.

Para os cruzamentos interiores de diagonais visíveis, introduzimos nomes provisórios X_{i,j}. A leitura do painel identifica quatro células com diagonais cruzadas:
- linha superior, célula entre as colunas 0 e 1;
- linha superior, célula entre as colunas 2 e 3;
- linha inferior, célula entre as colunas 1 e 2;
- linha inferior, célula entre as colunas 3 e 4.

Cada uma dessas quatro células contém um encontro interior das diagonais. Os nomes X_{i,j} identificam somente a posição no desenvolvimento, não uma classe global já determinada.

## 3. Contagem da subdivisão no desenvolvimento

A figura contém oito células retangulares (quatro colunas por duas faixas). Quatro células têm diagonais cruzadas, produzindo quatro triângulos cada; as outras quatro têm uma diagonal, produzindo dois triângulos cada.

Assim, a contagem de faces é:
[
F_{mathrm{dev}}=4cdot4+4cdot2=24.
]

A contagem de vértices do desenvolvimento é:
[
V_{mathrm{dev}}=15+4=19,
]
sendo 15 posições da grade e quatro encontros interiores de diagonais.

O contorno retangular tem 12 arestas elementares: quatro no topo, quatro na base e duas em cada lateral. A contagem de arestas da subdivisão pode ser obtida pela fórmula de Euler para um disco:
[
V_{mathrm{dev}}-E_{mathrm{dev}}+F_{mathrm{dev}}=1,
]
logo
[
E_{mathrm{dev}}=19+24-1=42.
]

Auditoria adicional por incidências: cada triângulo tem três lados, totalizando 72 incidências de lados; 12 são lados de fronteira e os restantes 60 formam 30 arestas interiores compartilhadas por dois triângulos. Portanto:
[
E_{mathrm{dev}}=12+30=42.
]

As duas contagens de arestas coincidem. O resultado é a contagem de uma subdivisão plana com fronteira, não a contagem de células do toro quociente.

## 4. Comparação com o link combinatório

A reconstrução independente baseada nos face pairings publicados (Etapas 259 e 261) fornece para o link quociente:
[
(V,E,F)_{mathrm{link}}=(12,36,24),qquad chi=0.
]

O desenvolvimento tem 19 ocorrências de vértices e 42 ocorrências de arestas, enquanto o quociente tem 12 classes de vértices e 36 classes de arestas. As diferenças são compatíveis com identificações de borda e de incidências na passagem do desenvolvimento ao toro; não determinam, sozinhas, quais pontos ou arestas devem ser identificados.

Em particular, não se deve concluir que os quatro centros X_{i,j} correspondem a quatro vértices globais distintos, nem atribuir-lhes IDs V_k, antes de acompanhar os mapas de face.

## 5. Limite de leitura

Esta etapa fixa o esqueleto de incidências do desenvolvimento e reconcilia a contagem de 24 triângulos com as 24 ocorrências combinatórias T_{t,v}. Ainda não atribui, região por região, os rótulos Δ_i^j, nem a ordem dos três vértices de cada triângulo. Também não determina os edge-paths orientados μ e λ.

A tabela detalhada de regiões deve ser preenchida somente após conferir cada canto e lado no desenho. Onde a figura não permite uma identificação inequívoca, a entrada deve permanecer indeterminada.

## 6. Próximo passo

Na Etapa 266, construir a lista de 24 faces do desenvolvimento com nomes locais dos cantos e lados, começando pelas células com diagonais cruzadas, cujos centros X_{i,j} são explícitos. Depois confrontar o grafo de adjacência dessa lista com o multigrafo etiquetado da Etapa 261. A identificação dos lados de fronteira e dos caminhos μ, λ permanece posterior a essa comparação.

## 7. Classificação

**Resultado geométrico-combinatório desta etapa:** contagens do desenvolvimento retangular (19 vértices, 42 arestas, 24 triângulos) e consistência de Euler para um disco.

**Não concluído:** mapa de quociente para o toro, correspondência de rótulos Δ_i^j com T_{t,v}, e ciclos periféricos.

Não há alegação de novidade; trata-se da reconstrução de uma figura publicada.
