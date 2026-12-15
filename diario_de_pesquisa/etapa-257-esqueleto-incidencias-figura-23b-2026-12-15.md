# Etapa 257 — Esqueleto de incidências da Figura 2.3(b) — 15/12/2026

## 1. Fonte e escopo

Leitura direta da Figura 2.3(b), página impressa 5, do artigo de Ibarra, Mathews e Purcell:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A figura é a vizinhança triangulada da cúspide da strand. A seta μ aponta na direção vertical e λ na direção horizontal. A descrição textual do artigo informa que as três cúspides herdam a triangulação mostrada na Figura 2.3 (página impressa 4).

## 2. Coordenadas do esqueleto retangular

Adotamos cinco posições horizontais (i=0,1,2,3,4) e três níveis (j=0,1,2). Denotamos a posição por (v_{i,j}). Esta nomenclatura identifica ocorrências no desenho, não classes no quociente.

Os 15 identificadores do esqueleto são:
[
{v_{i,j}:0leq ileq4, 0leq jleq2}.
]

A figura exibe três linhas horizontais principais, cada uma com quatro segmentos consecutivos:
[
h_{i,j}=[v_{i,j},v_{i+1,j}],quad i=0,1,2,3, j=0,1,2.
]
Total: 12 segmentos horizontais.

Exibe cinco linhas verticais principais, cada uma com dois segmentos consecutivos:
[
s_{i,j}=[v_{i,j},v_{i,j+1}],quad i=0,1,2,3,4, j=0,1.
]
Total: 10 segmentos verticais.

Portanto o esqueleto ortogonal possui 15 ocorrências de vértice e 22 segmentos de base.

## 3. Rótulos geométricos visíveis

No nível superior (j=0), da esquerda para a direita, os rótulos são:
[
r, x, r', x, r.
]

No nível intermediário (j=1):
[
y, p, y, p, y.
]

O nível inferior (j=2) contém três pontos destacados em vermelho nas posições extremas e central; as posições intermediárias pertencem à malha visual, mas não recebem na figura o mesmo destaque de cor. Não atribuímos rótulos geométricos adicionais aos pontos inferiores sem transcrição mais detalhada.

## 4. Diagonais: observação e limite

A figura contém diagonais internas em várias das oito células retangulares do esqueleto. Elas são essenciais para a subdivisão triangular e não estão incluídas nos 22 segmentos horizontais/verticais acima.

Nesta etapa não foi concluída uma lista inequívoca de cada diagonal com seus extremos, nem foi resolvido se todos os cruzamentos visuais de diagonais correspondem a vértices ou apenas a cruzamentos de segmentos no desenho. Assim, não se afirma que o esqueleto ortogonal seja o 1-esqueleto completo da triangulação.

## 5. O que não se pode concluir ainda

A malha de 15 posições e 22 segmentos não determina:
- as identificações de borda que formam o toro;
- a lista completa das diagonais;
- os 24 triângulos como triplas ordenadas;
- a orientação de cada triângulo;
- a correspondência com as ocorrências ((t,v)) e as classes (C_0,ldots,C_7);
- edge-paths concretos de μ e λ.

A seta μ e a seta λ indicam direções periféricas na representação, mas não são, por si sós, uma lista de arestas orientadas.

## 6. Relação com a Etapa 251 e classificação

A reconstrução combinatória da Etapa 251, baseada nos face pairings da Tabela 2.2, permanece independente e inalterada: 24 triângulos ((t,v)), 8 classes globais de vértices e 36 arestas no link. A presente etapa constrói apenas um esqueleto de coordenadas da figura para orientar a transcrição futura.

**Resultado:** identificadores para as 15 posições da malha principal e descrição explícita dos 22 segmentos ortogonais.

**Pendente:** transcrever e classificar todas as diagonais; resolver incidências e identificações; construir a tabela completa de faces e o isomorfismo marcado.

Nenhuma alegação de novidade é feita. Trata-se da reconstrução de uma figura publicada, mantendo separados os dados observados e os que ainda exigem prova.
