# Etapa 258 — Auditoria das diagonais e do estatuto dos pontos da Figura 2.3(b) — 15/12/2026

## 1. Fonte primária e inspeção

Foi reaberto o PDF de Ibarra, Mathews e Purcell, *On Geometric Triangulations of Double Twist Knots*:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A página impressa 5 contém a Figura 2.3. A inspeção da imagem renderizada confirma que o painel (B) é a vizinhança da cúspide da strand. O texto do artigo afirma que as três cúspides herdam a triangulação da Figura 2.3; a Tabela 2.2 fornece os face pairings da triangulação de oito tetraedros (pp. 4–5 do PDF).

## 2. Correção de escopo da Etapa 257

A Etapa 257 introduziu cinco posições horizontais e três níveis como uma grade de referência, e contou 15 posições e 22 segmentos ortogonais. Essa descrição é útil como sistema de coordenadas para a imagem, mas a expressão “15 ocorrências de vértice” foi forte demais.

A figura destaca pontos vermelhos e azuis em posições específicas. Outras interseções de linhas, especialmente na borda inferior, não recebem o mesmo marcador. A mera interseção gráfica de traços ou a posição numa grade auxiliar não prova que o ponto seja um vértice da triangulação. Assim:
- mantemos (v_{i,j}) apenas como coordenadas auxiliares de leitura;
- não declaramos que todos os 15 (v_{i,j}) sejam vértices combinatórios;
- mantemos os 22 segmentos apenas como esqueleto ortogonal visual, não como lista certificada de arestas do link.

## 3. Diagonais

A Figura 2.3(b) contém diagonais em várias regiões, e suas disposições não podem ser substituídas por uma regra uniforme “uma diagonal por retângulo”. Há regiões com subdivisão visual mais rica, inclusive encontros de diagonais e subdivisões que produzem múltiplos triângulos.

A imagem permite afirmar que as diagonais são parte essencial da malha. Porém, sem uma transcrição de incidências ponto a ponto, não é seguro converter cada cruzamento aparente em vértice, nem atribuir extremos a cada segmento diagonal apenas por alinhamento visual.

Por isso, esta etapa não publica uma lista artificial de diagonais. A enumeração será considerada concluída apenas quando cada diagonal tiver dois extremos identificados por ocorrências inequívocas e cada região triangular puder ser reconstruída a partir desses segmentos.

## 4. Contagem de faces: controle independente

A triangulação ideal da Tabela 2.2 contém oito tetraedros. A cúspide da strand encontra cada tetraedro em três vértices ideais locais, produzindo 24 ocorrências triangulares no link da cúspide. Essa contagem é consistente com a Figura 2.3(b), que mostra os triângulos rotulados pelos oito tetraedros, com três ocorrências por tetraedro.

Este controle confirma a contagem global de faces, mas não determina por si só os extremos das diagonais nem a correspondência entre cada triângulo gráfico e o índice local (v=1,2,3).

## 5. μ e λ

As setas μ e λ indicam as direções meridiana e longitudinal na representação. Elas não especificam, isoladamente, sequências orientadas de arestas. Nenhum edge-path foi inferido nesta etapa.

## 6. Estado atualizado

**Confirmado:**
- a Figura 2.3(b) representa uma triangulação do link da cúspide da strand;
- há 24 ocorrências triangulares, compatíveis com três triângulos por tetraedro;
- as diagonais têm papel essencial e a grade auxiliar não deve ser confundida com o 1-esqueleto completo.

**Corrigido:**
- os 15 pontos (v_{i,j}) da Etapa 257 são coordenadas auxiliares, não 15 vértices combinatórios certificados;
- os 22 segmentos ortogonais são um esqueleto visual, não uma lista completa de arestas do link.

**Pendente:**
- lista de vértices gráficos reais;
- lista de segmentos diagonais com extremos;
- tabela dos 24 triângulos com incidências e orientações;
- identificações de borda;
- correspondência marcada com ((t,v)) e (C_0,ldots,C_7);
- edge-paths de μ e λ e seu pareamento algébrico.

## 7. Próximo passo

A próxima etapa deve abandonar a grade como suposta estrutura simplicial e construir um grafo de ocorrências: cada ponto efetivamente marcado ou comprovadamente incidente recebe um ID; cada segmento desenhado recebe um ID e dois extremos; cada triângulo é então uma face limitada por três segmentos. A compatibilidade será testada contra os 24 triângulos combinatórios derivados da Tabela 2.2.

Nenhuma alegação de novidade é feita. Esta etapa é uma correção metodológica e uma auditoria de uma triangulação publicada.
