# Etapa 232 — Subdivisão baricêntrica por flags e complexo semissimplicial — 15/12/2026

## 1. Objetivo e resposta à obstrução anterior

A Etapa 231 mostrou que o quociente das células truncadas não é um poset de faces regular: existem laços e incidências repetidas. Portanto, não é correto identificar simplexos apenas pelo conjunto de vértices globais.

Nesta etapa adotamos uma solução mais cuidadosa: subdividimos cada poliedro truncado localmente pelo seu poset de faces e só depois impomos as identificações das faces hexagonais. Cada simplex é uma **ocorrência de uma cadeia estrita de faces locais** (flag). Se duas ocorrências distintas tiverem o mesmo conjunto de vértices globais, elas continuam sendo simplexos distintos.

O resultado é um **conjunto semissimplicial** com mapas de faces bem definidos, não um complexo simplicial abstrato.

## 2. Poset local do tetraedro truncado

Cada um dos oito tetraedros truncados tem:
- 12 vértices \((u,v)\), \(u\ne v\);
- 18 arestas: 12 curtas nas faces triangulares de truncamento e 6 longas;
- 8 faces: 4 triângulos de truncamento e 4 hexágonos;
- 1 célula tridimensional.

No total, antes das colagens, as contagens locais são
\[
( f_0,f_1,f_2,f_3 )=(96,144,64,8).
\]

Uma \(k\)-simplex local da subdivisão é uma cadeia estrita
\[
c_0<c_1<\cdots<c_k
\]
de células do poliedro, ordenadas por dimensão. A relação de incidência é calculada pela clausura transitiva do poset local, de modo que cadeias que saltam dimensões também são incluídas.

As 3.496 flags locais distribuem-se por dimensão como
\[
(312,1168,1440,576).
\]

## 3. Colagem e quociente semissimplicial

Para cada um dos 16 pares de hexágonos, a permutação da face transporta vértices, arestas e flags contidos na face. Identificamos apenas essas flags de fronteira. Flags que contêm o interior de um poliedro truncado não são coladas.

As aplicações de colagem preservam as dimensões e as cadeias de incidência. Os simplexos são mantidos como órbitas de ocorrências locais; não os colapsamos quando suas listas de vértices globais coincidem.

A contagem resultante é:

| Dimensão | Simplexos semissimpliciais |
|---|---:|
| 0 | 128 |
| 1 | 800 |
| 2 | 1.248 |
| 3 | 576 |

A característica de Euler é
\[
\chi=128-800+1248-576=0.
\]

## 4. Por que não é um complexo simplicial abstrato

Encontramos ocorrências distintas de simplexos com o mesmo conjunto de vértices globais:
- 48 ocorrências excedentes de arestas;
- 76 ocorrências excedentes de triângulos;
- 32 ocorrências excedentes de tetraedros.

Total: 156 duplicações de conjuntos de vértices. Isso confirma que não devemos substituir o modelo semissimplicial por um complexo simplicial abstrato. A distinção entre ocorrências é parte dos dados topológicos do quociente.

## 5. Verificação dos mapas de faces e do complexo de cadeias

Cada simplex é uma flag ordenada por dimensão. Os mapas de faces são obtidos removendo uma célula da cadeia e tomando a órbita da subflag.

O script verifica:
1. que as identificações das 16 faces hexagonais são recíprocas;
2. que as identidades semissimpliciais \(d_i d_j=d_{j-1}d_i\) valem para todas as dimensões em que estão definidas;
3. que a fronteira alternada satisfaz
   \[
   \partial_{k-1}\partial_k=0
   \]
   em dimensões 2 e 3;
4. que a característica de Euler do complexo é zero.

Assim, temos um complexo de cadeias semissimplicial efetivo, com bases explícitas de simplexos e operadores de fronteira determinados por flags. Não se trata apenas de uma contagem de órbitas.

## 6. Fronteira

A subdivisão induzida nas 32 faces triangulares de truncamento tem contagens
\[
(f_0,f_1,f_2)_{\partial}=(96,288,192),
\]
como esperado para a subdivisão baricêntrica das três superfícies de cúspide construídas na Etapa 229. A identificação das componentes continua sendo a já auditada: três toros.

## 7. Homologia sobre corpos finitos

Calculamos os postos das matrizes de fronteira por eliminação esparsa sobre três corpos:
\[
\mathbb F_2,\qquad \mathbb F_3,\qquad \mathbb F_{1000003}.
\]
Nos três casos, os postos coincidem:
\[
(\operatorname{rank}\partial_1,
\operatorname{rank}\partial_2,
\operatorname{rank}\partial_3)=(127,670,576).
\]
Logo, em cada um desses corpos, os números de Betti são
\[
(b_0,b_1,b_2,b_3)=(1,3,2,0).
\]

Esse resultado coincide com os números de Betti esperados para o exterior compacto dos Borromeanos. A coincidência em três características é uma verificação computacional forte, mas **não é uma determinação da homologia integral** nem exclui, por si só, torção em grupos integrais. O script não calcula formas normais de Smith.

## 8. Limites e próximo passo

Concluímos uma estrutura semissimplicial ordenada, suas aplicações de face e o complexo de cadeias. Isso resolve o obstáculo da Etapa 231 sem fingir que o quociente é um complexo simplicial abstrato.

Ainda não calculamos:
- homologia integral e torção;
- cochains meridianas explícitas neste modelo;
- diagonal de Alexander–Whitney;
- produtos cup em nível de cochains;
- cochains primitivas e o produto de Massey triplo.

**Etapa 233:** definir a diagonal de Alexander–Whitney diretamente nas flags semissimpliciais, verificar que é um mapa de cadeias e construir representantes de cohomologia de grau um para as três classes meridianas. Depois disso, testaremos os produtos cup e iniciaremos a construção do produto de Massey, comparando o resultado com o benchmark clássico \(\pm(1,0,-1)\) da Etapa 226.

## 9. Referência de entrada

- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, arXiv:2504.09901, seção 2.1 e Tabela 2.2. Os emparelhamentos dos oito tetraedros são dados importados da fonte; a subdivisão por flags e as verificações acima são a construção computacional desta etapa.

Nenhuma alegação de novidade topológica é feita.
