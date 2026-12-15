# Etapa 266 — Lista local das 24 faces do desenvolvimento da Figura 2.3(B) — 15/12/2026

## 1. Fonte primária e leitura geométrica

Foi inspecionada a página impressa 5 (página PDF de índice 4), Figura 2.3(B), de Ibarra, Mathews e Purcell, *On Geometric Triangulations of Double Twist Knots*:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

O painel (B) mostra um retângulo subdividido em quatro colunas e duas linhas de células. As diagonais produzem quatro células com cruzamento interior (superior-coluna 0, superior-coluna 2, inferior-coluna 1, inferior-coluna 3) e quatro células com uma diagonal simples (as demais). Esta leitura coincide com a imagem da Figura 2.3(B), não com o painel (A).

## 2. Notação local

Seja (P_{i,j}), (i=0,1,2), (j=0,ldots,4), a grade de 15 posições. Para a célula (S_{r,c}), com (r=0,1) e (c=0,ldots,3), definimos os cantos em ordem cíclica:
[
A=P_{r,c},quad B=P_{r,c+1},quad C=P_{r+1,c+1},quad D=P_{r+1,c}.
]

Nas quatro células com diagonais cruzadas, (X_{r,c}) denota o encontro interior das duas diagonais. É uma ocorrência local do desenvolvimento, ainda sem classe global no toro.

## 3. Lista das 24 faces

Cada linha abaixo é um triângulo fechado especificado pelos seus três vértices locais. Os identificadores (F_{r,c,k}) são nomes novos para esta tabela; não devem ser confundidos com os rótulos impressos (Delta_i^j).

| Célula | Tipo | Faces (conjuntos de vértices) |
|---|---|---|
| (S_{0,0}) | cruzada | (F_{0,0,1}=(A,B,X_{0,0})); (F_{0,0,2}=(B,C,X_{0,0})); (F_{0,0,3}=(C,D,X_{0,0})); (F_{0,0,4}=(D,A,X_{0,0})) |
| (S_{0,1}) | diagonal (AC) | (F_{0,1,1}=(A,B,C)); (F_{0,1,2}=(A,C,D)) |
| (S_{0,2}) | cruzada | (F_{0,2,1}=(A,B,X_{0,2})); (F_{0,2,2}=(B,C,X_{0,2})); (F_{0,2,3}=(C,D,X_{0,2})); (F_{0,2,4}=(D,A,X_{0,2})) |
| (S_{0,3}) | diagonal (AC) | (F_{0,3,1}=(A,B,C)); (F_{0,3,2}=(A,C,D)) |
| (S_{1,0}) | diagonal (AC) | (F_{1,0,1}=(A,B,C)); (F_{1,0,2}=(A,C,D)) |
| (S_{1,1}) | cruzada | (F_{1,1,1}=(A,B,X_{1,1})); (F_{1,1,2}=(B,C,X_{1,1})); (F_{1,1,3}=(C,D,X_{1,1})); (F_{1,1,4}=(D,A,X_{1,1})) |
| (S_{1,2}) | diagonal (AC) | (F_{1,2,1}=(A,B,C)); (F_{1,2,2}=(A,C,D)) |
| (S_{1,3}) | cruzada | (F_{1,3,1}=(A,B,X_{1,3})); (F_{1,3,2}=(B,C,X_{1,3})); (F_{1,3,3}=(C,D,X_{1,3})); (F_{1,3,4}=(D,A,X_{1,3})) |

A tabela contém (4+2+4+2+2+4+2+4=24) faces.

## 4. Auditoria de incidências no desenvolvimento

A partir da lista de triângulos e das identificações locais (A,B,C,D) entre células vizinhas, obtém-se:

- 19 vértices do desenvolvimento: 15 posições (P_{i,j}) e quatro centros (X_{r,c});
- 42 arestas distintas;
- 12 arestas de fronteira, cada uma incidente a uma única face;
- 30 arestas interiores, cada uma incidente a exatamente duas faces;
- 72 incidências de lados triangulares, pois (3cdot24=72).

Não aparece aresta com mais de duas incidências. A contagem de Euler é (19-42+24=1), como esperado para um disco.

A adjacência dual do desenvolvimento tem 30 adjacências através de arestas interiores. Faces junto aos cantos da fronteira podem ter apenas uma ou duas faces vizinhas; portanto, não se deve exigir grau 3 antes de efetuar as colagens de borda.

## 5. Relação com a triangulação do toro

Na reconstrução semissimplicial das Etapas 259 e 261, o link quociente tem 24 faces e 36 órbitas de arestas, todas com pareamento. O desenvolvimento plano tem 30 arestas interiores e 12 arestas de fronteira. Se, como sugerido pela topologia do desenvolvimento, as 12 arestas de fronteira forem emparelhadas em seis pares, a contagem resultante será (30+6=36) arestas no quociente.

Esta igualdade é uma verificação de contagem necessária, não a identificação dos seis pares. A Figura 2.3(B), isoladamente, não substitui a aplicação dos mapas de face da Tabela 2.2. A lista acima ainda não associa os identificadores (F_{r,c,k}) aos rótulos (Delta_i^j), nem aos triângulos combinatórios (T_{t,v}).

## 6. Limites e próximo passo

Concluído:
- lista explícita dos 24 triângulos no desenvolvimento;
- vértices e lados locais determinados por (P_{i,j}) e (X_{r,c});
- contagens de incidência e auditoria de Euler do disco.

Em aberto:
- transcrição inequívoca dos rótulos (Delta_i^j) em cada face (F_{r,c,k});
- identificação dos 12 pares de extremidades de arestas na borda do desenvolvimento;
- correspondência entre os 24 (F_{r,c,k}) e os 24 (T_{t,v});
- edge-paths orientados (mu) e (lambda).

Próxima etapa: usar os mapas de face da Tabela 2.2 para determinar as colagens das 12 arestas de fronteira e comparar a adjacência resultante com a Etapa 261. A associação dos rótulos gráficos será feita apenas quando as incidências combinatórias a restringirem.

## 7. Classificação

**Resultado desta etapa:** reconstrução local explícita das 24 faces do desenvolvimento retangular e auditoria de suas incidências.

**Não concluído:** quociente marcado, correspondência (F_{r,c,k}leftrightarrow T_{t,v}), nem ciclos periféricos.

Trata-se da reconstrução de uma triangulação publicada. Não há alegação de novidade.
