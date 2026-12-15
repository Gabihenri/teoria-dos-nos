# Etapa 231 — Auditoria das incidências e obstrução à subdivisão simplicial ingênua — 15/12/2026

## 1. Pergunta

A Etapa 230 contou as órbitas de vértices, arestas e faces obtidas pelas colagens dos oito poliedros truncados. Nesta etapa verificamos uma questão anterior à construção do complexo de cadeias: as aplicações quocientes das faces são regulares? Em particular, cada aresta global tem dois extremos distintos e cada hexágono mantém seis vértices e seis arestas distintos?

## 2. Método

Reutilizamos a Tabela 2.2 da triangulação ideal, verificando primeiro a reciprocidade dos 32 emparelhamentos. Em seguida:
- construímos as 16 colagens distintas de hexágonos;
- calculamos as órbitas das 96 ocorrências locais de vértices e das ocorrências locais de arestas;
- mantemos os extremos de cada ocorrência local de aresta para detectar laços;
- percorremos os seis lados de cada hexágono e comparamos suas classes globais de vértices e arestas;
- enumeramos as cadeias locais de incidências vértice–aresta–face–poliedro e verificamos repetições após substituir células locais por suas órbitas globais.

O script é uma auditoria combinatória de incidências. Não tenta produzir uma triangulação por força bruta nem calcula homologia.

## 3. Resultado: há identificações não regulares

As contagens de órbitas da Etapa 230 permanecem:
- 16 órbitas de vértices;
- 56 órbitas de arestas.

Mas a análise dos extremos revela **oito ocorrências locais de arestas cujos dois extremos são identificados no quociente**. Portanto, essas ocorrências representam laços no quociente.

Além disso, **oito ocorrências locais de faces hexagonais** não têm seis vértices e seis arestas globais distintos: cada uma apresenta apenas quatro classes de vértices e cinco classes de arestas entre seus seis lados locais.

Isso mostra que a lista de órbitas da Etapa 230 não é, por si só, um complexo celular regular com poset de faces. A expressão “decomposição celular” usada ali precisava dessa ressalva: os números calculados são contagens de órbitas de células locais, e não uma certificação de regularidade das aplicações características.

## 4. Consequência para a subdivisão baricêntrica

Uma subdivisão baricêntrica construída apenas a partir das órbitas globais de células não é válida sem tratamento adicional. As cadeias de incidência locais podem colapsar para a mesma sequência de rótulos globais; o script encontra 32 excessos de repetição nas cadeias ingênuas vértice–aresta–face–poliedro.

Assim, não afirmamos que a subdivisão baricêntrica ingênua produza um complexo simplicial. Também não construímos ainda matrizes de fronteira: fazê-lo sobre células cujas aplicações características não foram resolvidas poderia ocultar identificações e produzir um cálculo incorreto.

## 5. Correção formal da Etapa 230

A Etapa 230 deve ser lida como uma auditoria das órbitas combinatórias das células truncadas. As fórmulas
[
16-56+48-8=0
]
e
[
16-48+32=0
]
são verificações aritméticas dessas contagens e da fronteira, não uma prova independente de que a estrutura quociente é uma CW-complex regular. A identificação topológica com o núcleo compacto continua apoiada na triangulação ideal e em seus emparelhamentos publicados; a estrutura celular precisa de uma subdivisão que resolva as incidências não regulares.

## 6. Próxima etapa

Etapa 232 — construir uma triangulação por incidências locais com vértices auxiliares distintos antes do quociente. O algoritmo deverá:
1. subdividir cada aresta e cada face em suas cópias locais, sem identificar prematuramente extremos ou lados;
2. induzir as subdivisões pelas aplicações de emparelhamento;
3. verificar que os simplexos resultantes têm vértices distintos;
4. verificar que simplexos diferentes não repetem o mesmo conjunto de vértices;
5. construir as matrizes de fronteira e testar \\(\partial^2=0\\);
6. conferir que a fronteira induzida é compatível com os três toros da Etapa 229.

Se uma subdivisão finita uniforme não resolver todas as identificações, registraremos precisamente a obstrução e usaremos uma estrutura semissimplicial ou um complexo Δ com incidências explícitas, sem chamar isso de complexo simplicial.

## 7. Referência

- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, arXiv:2504.09901, seção 2.1, Tabela 2.2 e Figura 2.3. Os emparelhamentos são dados importados da fonte; a auditoria de incidências é nossa verificação computacional.

Nenhuma alegação de novidade é feita.


## Complemento após a Etapa 232

A obstrução descrita aqui foi tratada sem colapsar ocorrências com o mesmo conjunto de vértices globais. A Etapa 232 constrói a subdivisão por flags locais e obtém um conjunto semissimplicial com mapas de faces verificados e ∂²=0. O resultado não é um complexo simplicial abstrato: as ocorrências duplicadas são mantidas como simplexos distintos. Ver o relatório e o script da Etapa 232.
