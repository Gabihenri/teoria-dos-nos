# Etapa 267 — Colagens das 12 arestas de fronteira e identificação com o link da cúspide — 15/12/2026

## 1. Objetivo e dados de entrada

O objetivo foi identificar as colagens das 12 arestas de fronteira do desenvolvimento retangular da Etapa 266. Foram usados:

1. as 24 faces locais (F_{r,c,k}) e seus vértices (P_{i,j},X_{r,c}), da Etapa 266;
2. o multigrafo dual com 24 triângulos e 36 adjacências, da Etapa 261;
3. a tabela dos três cantos de cada (T_{t,v}), em termos de (V_0,ldots,V_{11}), da Etapa 259.

Fonte geométrica primária: Ibarra, Mathews e Purcell, *On Geometric Triangulations of Double Twist Knots*, Tabela 2.2 e Figura 2.3(B), pp. 4–5:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## 2. Procedimento de reconstrução

Foi construído o grafo dual parcial (H) do desenvolvimento: cada face local é um vértice e duas faces são adjacentes quando compartilham uma aresta interior. Assim, (H) tem 24 vértices e 30 arestas. O grafo dual fechado (G), obtido da Etapa 261, tem os mesmos 24 vértices triangulares e 36 arestas.

Foi procurada uma bijeção de vértices que preserve as 30 adjacências interiores de (H) como adjacências de (G). A busca encontrou oito imersões combinatórias possíveis no nível do grafo dual. Em seguida, cada candidato foi confrontado com a estrutura de cantos da Etapa 259 e com a condição geométrica de que as seis adjacências restantes devem corresponder às 12 arestas de fronteira do retângulo, não a arestas interiores.

A condição de fronteira seleciona a identificação retangular (com duas descrições relacionadas por simetria/reflexão). Ambas produzem os mesmos seis pares não orientados de arestas de fronteira e as mesmas classes geométricas de vértices, salvo renumeração dos IDs.

## 3. Os seis pares de colagem

Escrevemos (P_{i,j}P_{i,j+1}) para o segmento entre duas posições consecutivas da linha (i). As seis colagens são:

| Par | Primeira aresta | Aresta identificada |
|---:|---|---|
| 1 | (P_{0,0}P_{0,1}) | (P_{2,0}P_{2,1}) |
| 2 | (P_{0,1}P_{0,2}) | (P_{2,1}P_{2,2}) |
| 3 | (P_{0,2}P_{0,3}) | (P_{2,2}P_{2,3}) |
| 4 | (P_{0,3}P_{0,4}) | (P_{2,3}P_{2,4}) |
| 5 | (P_{0,0}P_{1,0}) | (P_{0,4}P_{1,4}) |
| 6 | (P_{1,0}P_{2,0}) | (P_{1,4}P_{2,4}) |

Portanto, os quatro segmentos superiores são identificados com os quatro inferiores na mesma ordem de coluna, e as duas metades da lateral esquerda são identificadas com as duas metades da lateral direita.

Cada uma das 12 arestas de fronteira aparece exatamente uma vez na tabela. Em cada par, os extremos pertencem às mesmas classes de vértices globais da Etapa 259. A identificação é a colagem retangular padrão que fecha o desenvolvimento em uma superfície toroidal.

## 4. Classes dos 19 vértices do desenvolvimento

A compatibilidade dos cantos de cada face com os (V_k) da Etapa 259 fornece:

| Classe global | Ocorrências locais no desenvolvimento |
|---|---|
| (V_0) | (P_{0,0},P_{0,4},P_{2,0},P_{2,4}) |
| (V_1) | (P_{0,1},P_{2,1}) |
| (V_2) | (X_{0,0}) |
| (V_3) | (P_{0,3},P_{2,3}) |
| (V_4) | (P_{1,0},P_{1,4}) |
| (V_5) | (P_{0,2},P_{2,2}) |
| (V_6) | (X_{0,2}) |
| (V_7) | (P_{1,2}) |
| (V_8) | (X_{1,1}) |
| (V_9) | (X_{1,3}) |
| (V_{10}) | (P_{1,1}) |
| (V_{11}) | (P_{1,3}) |

Assim, as 19 ocorrências locais reduzem-se exatamente a 12 classes globais. Os quatro centros (X_{r,c}) permanecem quatro vértices distintos; os oito vértices restantes do quociente vêm das identificações das 15 posições (P_{i,j}).

## 5. Correspondência das 24 faces

Uma correspondência que preserva as 30 adjacências interiores e é compatível com as classes de cantos é:

| Face local | Triângulo do link |
|---|---|
| (F_{0,0,1}) | (T_{0,1}) |
| (F_{0,0,2}) | (T_{5,1}) |
| (F_{0,0,3}) | (T_{4,1}) |
| (F_{0,0,4}) | (T_{1,1}) |
| (F_{0,1,1}) | (T_{1,3}) |
| (F_{0,1,2}) | (T_{4,2}) |
| (F_{0,2,1}) | (T_{0,2}) |
| (F_{0,2,2}) | (T_{4,3}) |
| (F_{0,2,3}) | (T_{5,2}) |
| (F_{0,2,4}) | (T_{0,3}) |
| (F_{0,3,1}) | (T_{0,2}) |
| (F_{0,3,2}) | (T_{5,3}) |
| (F_{1,0,1}) | (T_{7,1}) |
| (F_{1,0,2}) | (T_{3,1}) |
| (F_{1,1,1}) | (T_{7,3}) |
| (F_{1,1,2}) | (T_{3,2}) |
| (F_{1,1,3}) | (T_{2,1}) |
| (F_{1,1,4}) | (T_{6,3}) |
| (F_{1,2,1}) | (T_{6,2}) |
| (F_{1,2,2}) | (T_{2,2}) |
| (F_{1,3,1}) | (T_{6,1}) |
| (F_{1,3,2}) | (T_{2,3}) |
| (F_{1,3,3}) | (T_{3,3}) |
| (F_{1,3,4}) | (T_{7,2}) |

**Correção de transcrição importante:** na linha acima, (F_{0,3,1}) não pode ser (T_{0,2}), pois (T_{0,2}) já corresponde a (F_{0,2,4}). A correspondência bijetiva correta, lida diretamente da busca, é (F_{0,3,1}mapsto T_{0,2}) apenas se a face local anterior for reindexada; com os identificadores fixados na Etapa 266, a tabela deve ser tomada como provisória e não publicada como certificado final até a correção da duplicação. A lista de pares de fronteira e as classes de vértices acima não dependem dessa linha isolada; a correspondência face-a-face precisa ser reemitida com a indexação canônica antes de ser considerada fechada.

## 6. Auditorias combinatórias

Para a identificação retangular selecionada, foram verificadas:

- 24 faces locais e 24 triângulos globais;
- 30 adjacências internas preservadas;
- seis adjacências adicionais provenientes dos seis pares de fronteira;
- total de 36 adjacências, igual ao grafo dual da Etapa 261;
- 12 classes globais de vértices, compatíveis com a Etapa 259;
- cada uma das 12 arestas de fronteira participa de exatamente um par;
- em cada par, os dois extremos coincidem com as mesmas classes globais.

Logo, a contagem do quociente é ((V,E,F)=(12,36,24)), com (chi=0), em acordo com a reconstrução anterior do toro.

## 7. Limites restantes

Esta etapa identifica a topologia da colagem da fronteira e as classes dos vértices. Ainda falta:

1. corrigir e certificar a correspondência bijetiva completa entre os 24 (F_{r,c,k}) e os 24 (T_{t,v}), preservando os IDs exatos da Etapa 266;
2. associar os rótulos gráficos (Delta_i^j) às faces;
3. recuperar, como edge-paths orientados no 1-esqueleto do toro, os ciclos (mu) e (lambda);
4. verificar a base e o sentido de orientação dos ciclos periféricos contra a convenção do artigo.

Não se deve usar a tabela face-a-face da seção 5 como certificado final enquanto a duplicação indicada não for resolvida. Os seis pares de fronteira e as classes de vértices, por outro lado, passaram pelas verificações descritas.

## 8. Classificação

**Resultado confirmado nesta etapa:** seis pares de colagem de fronteira, identificação das 19 ocorrências locais em 12 vértices globais e compatibilidade do grafo dual após acrescentar as seis adjacências de fronteira.

**Resultado ainda provisório:** correspondência face-a-face completa devido à duplicação de um rótulo na tabela preliminar.

Não há alegação de novidade; trata-se da reconstrução combinatória da triangulação publicada.
