# Etapa 73 — Emparelhamento dos endpoints de T4_1 e T_b — 14/12/2026

**Estado:** construímos e testamos um algoritmo combinatório que acompanha a identidade de cada fita através da palavra Morse kht++. O resultado determina o emparelhamento dos quatro endpoints no retângulo da apresentação, sem depender da leitura visual do SVG.

## 1. Método

O código oficial kht++ (sources/modules/Tangles.cpp, construtor Tangle::Tangle) fornece as regras dos cortes:
- x e y: as duas fitas adjacentes trocam de posição; a conectividade continua ao longo de cada fita;
- l e r: um par de extremidades é criado e conectado pelo cap;
- u: as duas fitas adjacentes são unidas pelo cup e removidas do corte.

Para calcular somente conectividade, não precisamos distinguir qual fita passa por cima no cruzamento. Ambos x e y induzem a mesma permutação de endpoints: a posição esquerda acima conecta à posição direita abaixo, e vice-versa. A diferença entre x e y é a informação de sobre/baixo, não a permutação das pontas.

O algoritmo mantém:
1. uma lista ordenada de ramos no corte;
2. os identificadores dos dois endpoints superiores T0,T1;
3. um grafo cujas arestas são os caps, cups e segmentos que chegam ao corte inferior;
4. a lista final de endpoints inferiores B0,B1.

Cada componente conexa do grafo deve ter exatamente dois endpoints de fronteira. Isso é verificado por asserção.

## 2. Resultado para T4_1

Palavra Morse:
    r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0

Orientações superiores: 10. Orientações inferiores reconstruídas: 01.

O grafo tem duas componentes:
- T0 ↔ T1;
- B0 ↔ B1.

Portanto, no retângulo kht++, os dois endpoints superiores estão emparelhados entre si e os dois inferiores também. Não há arco de fronteira superior-esquerdo a inferior-esquerdo nessa apresentação.

## 3. Resultado para T_b

Palavra Morse:
    l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2

Orientações superiores: 11. Orientações inferiores reconstruídas: 11.

O grafo tem duas componentes:
- T0 ↔ B0;
- T1 ↔ B1.

Portanto, no retângulo kht++, T_b tem dois arcos de passagem (through strands), preservando a ordem esquerda/direita dos endpoints superior e inferior.

## 4. Comparação

| Tangle | Emparelhamento dos quatro endpoints no retângulo |
|---|---|
| T4_1 | T0-T1, B0-B1 |
| T_b | T0-B0, T1-B1 |

A mudança de emparelhamento é uma informação topológica marcada: as duas apresentações não podem ser identificadas por uma isotopia que fixe ponto a ponto os quatro endpoints do retângulo. Para compará-las, é necessário mudar a identificação da fronteira ou considerar outra construção de tangle.

Esse resultado é compatível com uma construção envolvendo rotação e soma de tangles, mas não identifica qual rotação, nem determina a permutação dos punctures da esfera quatro-pontuada. Não inferimos a matriz da rotação a partir desse emparelhamento.

## 5. Código reproduzível e verificações

Foi adicionado:
scripts/reconstruct_khtpp_endpoint_pairings.py

O script:
- usa as palavras Morse oficiais e orientações superiores do atlas kht++;
- implementa os movimentos de conectividade do construtor oficial;
- verifica que cada cup une orientações opostas;
- verifica que cada componente do grafo tem exatamente dois endpoints de fronteira;
- testa por assert os emparelhamentos obtidos para T4_1 e T_b.

Saída verificada:
- T4_1: B0 -- B1, T0 -- T1;
- T_b: B0 -- T0, B1 -- T1.

Número de cortes reconstruídos:
- T4_1: 14 (corte inicial mais 13 operações);
- T_b: 25 (corte inicial mais 24 operações).

## 6. Consequências e limites

**Consequência confirmada:** a apresentação retangular de T4_1 tem emparelhamento horizontal (topo-topo e base-base), enquanto T_b tem emparelhamento vertical (topo-base).

**Ainda não determinado:**
- a ordem cíclica dos punctures A3, B2, C2, C3, D2, E2, E3 nas figuras dos artigos;
- qual puncture é o distinguido na parametrização S2_4,*;
- qual par de arcos da fronteira corresponde à longitude/meridiano no duplo recobrimento;
- qual elemento do grupo modular leva a marcação kht++ à marcação KWZ22;
- se o emparelhamento de T_b resulta da rotação de pi/2 descrita em §7.8, ou de uma convenção de soma adicional.

Importante: T_i e B_i são nomes dos endpoints superior/inferior, indexados da esquerda para a direita no retângulo do kht++. Não são os rótulos A3, B2, etc. dos desenhos de publicação.

## 7. Próxima etapa

1. Recuperar o diagrama SVG efetivo ou reproduzi-lo com a função Tangle::to_svg do código oficial.
2. Comparar a disposição retangular e a orientação dos endpoints com as figuras publicadas.
3. Traduzir o emparelhamento do retângulo para a ordem cíclica na esfera de fronteira, identificando explicitamente o puncture distinguido.
4. Só então calcular a ação na base de slopes.
5. Investigar se o tangle-sum de §7.8 pode ser reconstituído por uma composição explícita de marcações e permutações de endpoints.

## 8. Fontes

- Código oficial kht++, construtor e operações de cortes: https://github.com/cbz20/khtpp/blob/a8be0afe9d8e80396449eeb891930b62f47a0cf8/sources/modules/Tangles.cpp
- Cabeçalho com a declaração de to_slices: https://github.com/cbz20/khtpp/blob/a8be0afe9d8e80396449eeb891930b62f47a0cf8/sources/headers/Tangles.h
- Atlas kht++, T4_1: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Atlas kht++, T_b: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

## 9. Classificação

- **Fato confirmado pelo código:** cruzamentos x/y permutam os dois ramos adjacentes; caps l/r criam um par conectado; cup u conecta e remove o par.
- **Cálculo reproduzido:** emparelhamento T0-T1, B0-B1 para T4_1.
- **Cálculo reproduzido:** emparelhamento T0-B0, T1-B1 para T_b.
- **Fato de topologia marcada:** os emparelhamentos são distintos relativamente aos quatro endpoints fixados do retângulo.
- **Não demonstrado:** a correspondência com rótulos de punctures das figuras.
- **Não demonstrado:** a matriz efetiva da rotação e a identificação dos arcos de longitude/meridiano.

Pesquisa em andamento; sem alegação de originalidade ou prioridade. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
