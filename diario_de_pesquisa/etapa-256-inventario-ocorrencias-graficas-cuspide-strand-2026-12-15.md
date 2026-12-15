# Etapa 256 — Inventário de ocorrências gráficas da cúspide da strand — 15/12/2026

## 1. Fonte visual

Inspecionada diretamente a Figura 2.3(b), página impressa 5, do artigo de Ibarra, Mathews e Purcell, *On Geometric Triangulations of Double Twist Knots*:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A imagem mostra a vizinhança triangulada da cúspide da strand e indica as direções periféricas μ e λ. O artigo declara que as três cúspides herdam a triangulação ilustrada na Figura 2.3 (página impressa 4).

## 2. Sistema provisório de coordenadas do desenho

Para evitar nomes ambíguos, introduzimos identificadores de posição, não identificadores de classes no quociente:
- colunas visuais (i=0,1,2,3,4), da esquerda para a direita;
- níveis visuais (j=0,1,2), de cima para baixo.

O nível superior contém cinco pontos destacados, com rótulos geométricos visíveis, na ordem:
[
r, x, r', x, r.
]

O nível intermediário contém cinco posições:
[
y, p, y, p, y.
]
Os dois pontos (p) aparecem destacados em azul; o ponto central (y) aparece destacado em vermelho; os extremos (y) são indicados como vértices do contorno, sem o mesmo destaque colorido.

No nível inferior, a figura destaca três pontos vermelhos: os dois extremos e um ponto central. Há segmentos e diagonais que chegam a esse nível, mas a imagem não fornece uma lista textual de todos os vértices incidentes nem uma codificação numérica.

Este é um sistema de coordenadas de leitura da imagem. Os pares ((i,j)) são identificadores gráficos provisórios e não devem ser confundidos com os vértices locais (v=1,2,3) dos tetraedros.

## 3. Incidências que podem ser registradas com segurança

A imagem mostra:
- o segmento horizontal superior passando pelos cinco pontos superiores;
- a linha horizontal intermediária passando pelas cinco posições intermediárias;
- o contorno horizontal inferior;
- segmentos verticais e diagonais que subdividem a região;
- diagonais internas que não podem ser omitidas na reconstrução;
- 24 regiões triangulares, com rótulos (Delta_i^j), distribuídas pelos oito tetraedros.

Os nomes (r,r',x,y,p) são rótulos geométricos da figura. Repetições desses rótulos não autorizam identificar automaticamente os pontos correspondentes. Da mesma forma, cruzamentos aparentes de segmentos devem ser distinguidos de vértices de subdivisão apenas quando a incidência do desenho ou a construção publicada o confirmar.

## 4. O que ainda não foi transcrito

Não foi construída uma lista completa e auditável de:
1. todos os segmentos elementares da malha, cada um com seus dois extremos gráficos;
2. cada triângulo como tripla ordenada de ocorrências;
3. cada identificação entre ocorrências de borda;
4. a orientação induzida em cada face;
5. a correspondência entre as posições gráficas e as ocorrências ((t,v)) da tabela combinatória da Etapa 251.

Em particular, não atribuímos aqui os vértices inferiores não destacados a classes globais, nem inferimos que a repetição de um rótulo represente uma identificação específica.

## 5. Relação com a reconstrução combinatória anterior

A Etapa 251 continua fornecendo a triangulação combinatória do link derivada dos face pairings da Tabela 2.2: 24 triângulos indexados por ((t,v)), com três cantos por triângulo e oito classes globais de vértices (C_0,ldots,C_7).

A presente etapa acrescenta um sistema de coordenadas visuais para a figura, mas ainda não constrói um isomorfismo marcado entre os dois objetos. Não modifica os face pairings nem as classes (C_k).

## 6. Classificação e próximo passo

**Resultado:** inventário posicional conservador dos rótulos e níveis visuais da Figura 2.3(b), suficiente para fixar uma nomenclatura de trabalho.

**Não realizado:** transcrição integral das arestas e triângulos, identificação dos mapas de colagem, correspondência com ((t,v)), edge-paths de μ e λ, nem cálculo de interseção periférica.

**Próximo passo:** transcrever as arestas elementares da figura por pares de identificadores gráficos, preservando multiplicidades e distinguindo cruzamentos visuais de vértices. Só então enumerar as faces triangulares e testar compatibilidade com a tabela da Etapa 251.

Nenhuma alegação de novidade é feita; trata-se da reconstrução de uma triangulação publicada.
