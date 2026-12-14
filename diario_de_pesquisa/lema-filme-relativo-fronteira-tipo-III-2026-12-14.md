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


## Lema geral de isotopia de arcos PL no disco

Foi acrescentado ao capítulo um resultado mais geral: dois arcos PL propriamente embutidos em um disco, com os mesmos extremos na fronteira, são isotópicos relativamente à fronteira. A justificativa usa a decomposição do disco em duas regiões por cada arco, a colagem de homeomorfismos das regiões complementares e o teorema de Alexander para o disco.

Pondo a isotopia em posição geral relativamente a um arco fixo a, e mantendo colares dos extremos, as mudanças de a∩b_t ocorrem em número finito de eventos PL elementares. Depois de perturbação local, cada evento altera o número de interseções em dois, correspondendo a RII; entre eventos há isotopia planar.

Aplicação é condicional: exige que a faixa regular do movimento triangular seja isolável como disco com apenas esses dois arcos e sem outras partes do diagrama no interior. Ainda falta verificar esse isolamento e a compatibilidade das alturas no movimento triangular tridimensional.


## Critério tridimensional de lado constante

Foi formalizado um critério local: se o trecho espacial do ramo simples estiver contido numa vizinhança produto U×[-ε,ε] de uma subfaixa U do disco, não tocar o disco e permanecer numa única componente U×(0,ε) ou U×(-ε,0), então seu lado em relação ao disco é constante. Se a aresta móvel permanece no disco, os cruzamentos projetados têm sobre/baixo coerente; os eventos de nascimento/aniquilação de pares são RII.

A mera disjunção global do ramo com o disco não basta sem confinamento na vizinhança produto. Ainda falta provar, para cada peça Tipo III da triangulação, que a subfaixa, a vizinhança produto e os colares fixos podem ser escolhidos simultaneamente e de modo compatível com peças adjacentes.


## Lema da faixa tubular no núcleo compacto

Para um ramo PL cujo traço projetado é simples e cujo núcleo projetado está contido no interior do disco, se a coordenada de altura h(s) nunca se anula nesse núcleo compacto, então |h| atinge mínimo positivo δ. A projeção também tem distância positiva à fronteira do disco. Portanto existe uma faixa PL estreita U no interior e uma vizinhança produto U×(-δ/2,δ/2) que não encontra o ramo espacial. O sinal de h é constante.

Isso demonstra a vizinhança produto para o núcleo afastado das extremidades, em vez de apenas postulá-la. Não resolve os colares de entrada/saída, onde a altura pode tender a zero ou o ramo pode encontrar a borda do disco, nem exclui outros ramos projetados. A prova completa ainda exige tratar essas fronteiras e a compatibilidade entre peças.


## Extensão às extremidades: correção da hipótese de separação

Foi verificado que, se o ramo espacial completo \(\gamma:[0,1]\to\mathbb R^3\) é disjunto do disco triangular fechado \(D\subset\{z=0\}\), então sua altura \(h(s)\) nunca se anula. Como o intervalo é conexo e compacto, \(h\) tem sinal constante e \(|h|\) possui mínimo positivo em todo o arco, inclusive nos extremos cuja projeção está na fronteira do triângulo. Assim, a separação tubular não precisa ficar restrita a um núcleo afastado das extremidades.

O lema foi registrado na seção 21 do capítulo com hipóteses explícitas: projeção simples, extremos projetados na fronteira transversalmente e disjunção espacial do disco fechado. A conclusão é condicional: ainda é preciso provar que cada peça Tipo III da construção satisfaz essas hipóteses, que os colares permanecem fixos e que as faixas não interferem com outros ramos. A compatibilidade global entre peças permanece em aberto.


## Aplicação efetiva às peças de Tipo III

A auditoria da prova original de Prasolov–Sossinsky (§1.7, pp. 11–12) permite avançar além da formulação condicional. No movimento elementar, o disco triangular espacial \(\Delta\) tem interior disjunto do enlace. Uma aresta do enlace distinta das arestas que formam \(\partial\Delta\) também não pode encontrar essa fronteira, pois o enlace é espacialmente embutido.

Fixado o plano \(P\) de \(\Delta\), tome uma coordenada normal assinada \(h\). Para qualquer trecho conexo de ramo cuja projeção esteja contida no triângulo fechado, a disjunção espacial implica \(h\ne0\) em todo o trecho. Pela conexidade, o sinal é constante; em trechos compactos, há separação positiva uniforme. Em uma peça de Tipo III da subdivisão, o trecho projetado é precisamente um arco simples sem vértice nem cruzamento. Portanto a coerência de sobre/baixo nessa peça decorre da geometria do movimento, e não precisa ser postulada separadamente.

O capítulo recebeu a seção 22 com essa aplicação. Resultado: a lacuna específica de altura do Tipo III está fechada peça a peça, sob a descrição combinatória da subdivisão. Não está fechada a concatenação global dos movimentos relativos às fronteiras compartilhadas; tampouco estão concluídas as normalizações relativas à fronteira dos Tipos I e II.
