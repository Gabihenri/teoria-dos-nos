# Etapa 262 — Leitura geométrica ampliada da Figura 2.3(B) — 15/12/2026

## 1. Fonte primária e inspeção visual

Foi reaberta a versão integral do artigo de Dionne Ibarra, Daniel V. Mathews e Jessica S. Purcell, *On Geometric Triangulations of Double Twist Knots*, e inspecionada diretamente a página impressa 5, Figura 2.3(B).

Fonte: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

O texto do artigo afirma que a informação dos face pairings está na Tabela 2.2, em notação Regina, e que as três cúspides herdam a triangulação mostrada na Figura 2.3. A Figura 2.3(B) é intitulada “Labeled and triangulated knot strand cusp neighborhood”.

## 2. Transcrição visual segura

A figura apresenta:
- direção meridiana \(\mu\), indicada verticalmente à esquerda;
- direção longitudinal \(\lambda\), indicada horizontalmente na base;
- rótulos geométricos repetidos \(r,r',x,y,p\);
- regiões triangulares com rótulos dos tetraedros \(\Delta_i^j\).

Na borda superior, a sequência de pontos marcados é visualmente \(r,x,r',x,r\). Na faixa intermediária aparecem \(y,p,y,p,y\). Na borda inferior há três pontos vermelhos destacados. Os dois pontos \(p\) são azuis; os demais pontos destacados são vermelhos.

A leitura acima é uma transcrição de rótulos e posições visuais, não uma identificação de classes no quociente. Em particular, a repetição de um rótulo não prova por si só que as ocorrências sejam o mesmo vértice.

## 3. Ponte entre os rótulos de tetraedros e a tabela combinatória

A Tabela 2.2 identifica os oito tetraedros da seguinte maneira:
- \(t=0,1,2,3\) correspondem, respectivamente, a \(\Delta_1^1,\Delta_2^1,\Delta_3^1,\Delta_4^1\);
- \(t=4,5,6,7\) correspondem, respectivamente, a \(\Delta_1^2,\Delta_2^2,\Delta_3^2,\Delta_4^2\).

A última linha da Tabela 2.2 imprime novamente \(\Delta_4^1\), mas o desenho da Figura 2.3(B) e a sequência de oito tetraedros indicam que o último rótulo deve ser \(\Delta_4^2\). Mantém-se essa correção cruzada já documentada anteriormente.

Cada tetraedro contém três vértices locais pertencentes à cúspide strand, portanto determina três triângulos no link. Assim, a decomposição combinatória da Etapa 261 produz 24 ocorrências triangulares \(T_{t,v}\), com \(t=0,\ldots,7\) e \(v=1,2,3\).

## 4. O que a comparação permite — e o que ainda não permite

A inspeção confirma a compatibilidade dos rótulos de tetraedros e a presença das 24 regiões triangulares esperadas. A Tabela 2.2 permite determinar algebricamente o vizinho de cada lado de cada \(T_{t,v}\).

Entretanto, a figura impressa não enumera os três cantos de cada região com identificadores locais \(v,w\), nem fornece uma lista explícita de orientação de borda para cada triângulo. Portanto, não é seguro decidir apenas pela posição gráfica qual das três ocorrências de um tetraedro é \(T_{t,1}\), \(T_{t,2}\) ou \(T_{t,3}\).

A direção das setas \(\mu\) e \(\lambda\) fixa orientação global dos caminhos periféricos no desenho, mas ainda não determina uma sequência de arestas combinatórias. Para obter essa sequência é preciso acompanhar cada segmento gráfico até as colagens de borda, usando os mapas de face da Tabela 2.2.

## 5. Conclusão

**Resultado desta etapa:** leitura visual ampliada da Figura 2.3(B), confirmação dos rótulos periféricos e da correspondência dos oito rótulos \(\Delta_i^j\) com os índices \(t=0,\ldots,7\), além da separação explícita entre direção geométrica e caminho combinatório.

**Não concluído:** identificação individual dos 24 triângulos gráficos com os 24 pares \((t,v)\), identificação dos pontos gráficos com \(V_0,\ldots,V_{11}\), e edge-paths exatos de \(\mu\) e \(\lambda\).

Não se atribui aos rótulos repetidos uma equivalência não demonstrada. Não há alegação de novidade; trata-se da reconstrução de uma triangulação publicada.

## 6. Próximo passo

Construir uma tabela de incidência gráfica por região: para cada rótulo \(\Delta_i^j\) na figura, registrar sua posição, seus três cantos gráficos e seus três lados. Depois usar a adjacência combinatória da Etapa 261 para restringir as possíveis identificações. A orientação dos ciclos periféricos só será fixada após esse confronto.
