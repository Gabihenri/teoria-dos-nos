# Etapa 275 — Marcação combinatória das três cúspides — 15/12/2026

## 1. Objetivo

Determinar, diretamente dos 16 emparelhamentos de faces hexagonais do modelo compacto, quais triângulos de truncamento pertencem a cada componente de fronteira. O cálculo usa a mesma tabela \`ROWS\` do script \`borromean_semisimplicial_core.py\), sem transcrição paralela dos emparelhamentos.

## 2. Relação de equivalência

Os 32 triângulos de truncamento locais são indexados por
\[
(t,u),\qquad t\in\{0,\ldots,7\},\quad u\in\{0,1,2,3\}.
\]
Um triângulo \((t,u)\) pertence à face hexagonal local \(f\) precisamente quando \(u\in f\). Se a colagem emparelha \((t,f)\) com \((t',f')\) por uma bijeção de vértices \(\phi:f\to f'\), então identificamos
\[
(t,u)\sim(t',\phi(u)),\qquad u\in f.
\]
A relação transitiva gerada por todas as colagens determina as componentes de fronteira.

## 3. Resultado exato

O union-find aplicado às 16 colagens produz exatamente três classes:
\[
C_A=\{(0,0),(1,0),(2,0),(3,0)\},
\]
\[
C_B=\{(4,0),(5,0),(6,0),(7,0)\},
\]
e
\[
C_s=\{(t,u):t=0,\ldots,7,\ u=1,2,3\}.
\]
As cardinalidades são \(4,4,24\), somando os 32 triângulos locais.

As duas classes de quatro triângulos são as duas cúspides dos *crossing circles*. A classe de 24 triângulos é a cúspide da *knot strand*, de acordo com a identificação geométrica já auditada na Etapa 270.

**Ponto decisivo:** a componente strand não foi inferida apenas pela cardinalidade. A classe calculada coincide termo a termo com os 24 registros \((t,v)\), \(v=1,2,3\), usados na reconstrução do toro da Etapa 259/271. Portanto, agora há uma identificação combinatória explícita entre as faces truncadas locais e os 24 triângulos da triangulação periférica anterior.

## 4. Script reproduzível

Novo arquivo:
\`scripts/borromean_mark_cusp_components.py\`.

O script importa \`FACES\`, \`ROWS\`, \`parse\` e \`complete_face_map\` do modelo principal, constrói a relação de equivalência nos 32 triângulos e contém asserções para:
- as três componentes e tamanhos \(4,4,24\);
- a classe strand ser exatamente \(\{(t,1),(t,2),(t,3):0\le t\le7\}\);
- as duas classes crossing-circle serem as classes de \(u=0\) nos tetraedros \(0,\ldots,3\) e \(4,\ldots,7\).

A derivação foi conferida independentemente pela aplicação direta das bijeções da tabela de emparelhamentos: as classes resultantes são exatamente as três listadas acima.

## 5. Limite do resultado

Esta etapa marca os triângulos locais de truncamento e estabelece a correspondência de componentes. Ainda não constrói o mapa de cadeias da triangulação periférica de 24 triângulos para sua subdivisão baricêntrica no complexo semissimplicial.

Em particular, não foram ainda enumeradas as órbitas globais de flags que representam cada aresta periférica \(e_i\), nem transportados os valores de \(u_\mu\) às arestas semissimpliciais. Logo, **não há ainda extensão explícita tridimensional**.

## 6. Próxima etapa — Etapa 276

1. Usar as 24 faces \((t,u)\), \(u=1,2,3\), para filtrar as flags locais de fronteira.
2. Identificar os 144 2-simplexos semissimpliciais da subdivisão do toro strand; os 192 2-simplexos são a contagem da fronteira total, incluindo as duas cúspides crossing-circle.
3. Identificar suas 288 arestas e os vértices da fronteira.
4. Construir, em cada triângulo local, o mapa de subdivisão das três arestas antigas para caminhos de duas arestas baricêntricas.
5. Comparar as identificações induzidas pelas colagens e pelas 36 órbitas da Etapa 271.

Somente depois dessa comparação será legítimo transportar a cochain \(u_\mu\) e resolver o sistema global.

## 7. Classificação

Resultado combinatório exato, reproduzível por union-find sobre a tabela de emparelhamentos já auditada. Não é resultado de homologia nova e não constitui ainda a extensão de um cociclo ao núcleo.
