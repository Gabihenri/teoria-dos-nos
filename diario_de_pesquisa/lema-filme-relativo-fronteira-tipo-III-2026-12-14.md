# Lema de filme relativo à fronteira — Tipo III (14/12/2026)

## Resultado condicional demonstrado

Para um arco fixo a e uma família de arcos móveis b_t num disco Q, com extremos fixos em colares da fronteira, sem encontros adicionais com a fronteira, levantamentos espaciais disjuntos e ordem de altura constante, supondo tangências quadráticas isoladas e finitas, a sequência de diagramas é composta por isotopias planares relativas aos colares e movimentos RII.

## Prova

Em intervalos sem tangência, interseções transversais persistem e a configuração combinatória não muda. Perto de uma tangência isolada, coordenadas locais reduzem a diferença normal a u²-(t-t0), produzindo dois cruzamentos de um lado e nenhum do outro. A altura constante fixa os dados de sobre/baixo, logo o evento é RII. A finitude dos parâmetros críticos dá uma sequência finita.

## Aplicação e limite

Isso resolve a análise do filme para qualquer faixa que satisfaça as hipóteses. Ainda não prova que toda peça triangular de Tipo III induza uma família com extremos fixos, sem encontros de fronteira, e genérica. Essa é a ponte geométrica pendente.


## Precisão PL do evento RII

A forma quadrática u²-(t-t0) é a forma normal suave, não uma parametrização literalmente PL. Para a categoria PL, use o ramo fixo a={(x,0): |x|≤1} e o ramo móvel formado pelos segmentos de v_t=(0,-t) a p_-=(-1,1) e p_+=(1,1). Para t>0 há dois cruzamentos; em t=0 o vértice está sobre a; para t<0 não há cruzamentos. Com alturas constantes distintas, os levantamentos permanecem disjuntos e a mudança é o movimento RII PL.


## Correção do modelo com colares fixos

O exemplo anterior, com dois segmentos ligando o vértice móvel diretamente aos extremos, não era constante em colares dos extremos. O capítulo agora inclui o modelo corrigido: ramo fixo a={(x,0): -2≤x≤2}; ramo móvel com vértices p-=(-2,1), r-=(-1,1), v_t=(0,-t), r+=(1,1), p+=(2,1). Os segmentos extremos são fixos. Para t<0 não há cruzamentos; para t>0 há dois; em t=0 ocorre a passagem PL do vértice pela aresta. Levantamentos em z=1 e z=0 garantem disjunção espacial e sobre/baixo constante.

O modelo satisfaz a condição de colares fixos, mas ainda não demonstra que toda faixa de Tipo III oriunda do movimento triangular seja PL-equivalente a ele relativamente à fronteira e às peças adjacentes.


## Auditoria de fronteira do modelo explícito

A faixa do parâmetro deve ser t∈[-1/2,1/2], e não [-1,1]. Assim o vértice v_t=(0,-t) fica estritamente no interior do retângulo Q=[-2,2]×[-1,1]. A cadeia móvel encontra a fronteira somente nos extremos fixos p_- e p_+. O instante t=0 é uma configuração PL não genérica de vértice incidente a aresta, e não uma tangência quadrática suave; representa o mesmo salto combinatório de dois cruzamentos que caracteriza RII. O capítulo foi corrigido para explicitar essas distinções.
