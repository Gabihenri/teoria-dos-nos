# Etapa 244 — Inventário de incidências visíveis na Figura 2.3(b) — 15/12/2026

## 1. Fonte e escopo

Foi reaberta a fonte primária: Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, Figura 2.3, página impressa 5 (página PDF de índice 4), e Tabela 2.2.

PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A Figura 2.3(b) apresenta uma região retangular triangulada para a cúspide da strand. Esta etapa registra somente dados legíveis no desenho. Não presume que o retângulo seja um polígono fundamental com um sistema completo de colagens explicitado.

## 2. Inventário visual

A figura mostra:
- quatro posições de coluna ao longo da direção horizontal;
- duas faixas principais na direção vertical;
- rótulos de vértices na borda superior, na sequência visual r, x, r′, x, r;
- rótulos na linha horizontal intermediária, na sequência y, p, y, p, y;
- três vértices destacados na borda inferior, sem uma sequência textual equivalente de rótulos;
- triângulos identificados por símbolos Δ_i^j;
- uma indicação direcional μ vertical e uma indicação direcional λ horizontal.

A repetição dos rótulos r nas extremidades superiores e y nas extremidades da linha intermediária é compatível com identificações periódicas, mas não basta para especificar os mapas de colagem das arestas. A imagem não apresenta uma tabela de pareamento de cada aresta lateral, nem lista as correspondências entre vértices locais dos tetraedros.

## 3. Teste de suficiência para reconstruir os ciclos

Para transformar a leitura visual em edge-paths no link da cúspide, seriam necessários:
1. uma enumeração inequívoca dos vértices e arestas do desenho;
2. o pareamento orientado de cada aresta que atravessa as bordas do domínio;
3. a identificação de cada triângulo Δ_i^j com uma ocorrência (t,v) do modelo derivado da Tabela 2.2;
4. a orientação coerente das arestas após o quociente.

O desenho, por si só, não fornece explicitamente os itens 2 e 3. Em particular, os rótulos Δ_i^j identificam o tetraedro/face representado, mas a reconstrução anterior mostrou que o tetraedro contribui com três ocorrências de triângulos na cúspide da strand. A figura não imprime, junto a cada triângulo, o índice local v=1,2,3.

## 4. Correção de escopo da Etapa 243

Os lados esquerdo e inferior foram propostos na Etapa 243 como candidatos visuais associados às direções μ e λ. A leitura ampliada confirma apenas que μ e λ são indicadas vertical e horizontalmente. Não confirma que o caminho sobre o lado esquerdo, nem o caminho sobre o lado inferior, sejam por si mesmos ciclos fechados no quociente.

Assim, a afirmação |[μ]·[λ]|=1 permanece uma consequência condicional da hipótese de que os candidatos sejam geradores periféricos de um domínio fundamental de toro. Não foi calculada a interseção no complexo semissimplicial.

## 5. Resultado e pendências

- **Confirmado visualmente:** organização retangular, rótulos r,x,r′,x,r e y,p,y,p,y, triângulos Δ_i^j e direções μ,λ.
- **Compatível, mas não demonstrado:** periodicidade/identificação das extremidades a partir da repetição de rótulos.
- **Não obtido:** lista completa das arestas, mapas de pareamento orientados, correspondência triângulo-a-(t,v), edge-paths μ e λ.
- **Não calculado:** classe de homologia dos candidatos e número algébrico de interseção no toro reconstruído.

Conclusão: a Figura 2.3(b) é uma representação geométrica útil, mas não constitui sozinha uma especificação combinatória suficiente para extrair ciclos celulares sem escolhas adicionais. A próxima via rigorosa é reconstruir os mapas de faces e os vértices locais a partir da Tabela 2.2 e comparar a triangulação resultante com a figura por um isomorfismo marcado, preservando rótulos e orientação.

Esta etapa é uma auditoria de suficiência dos dados da fonte; não estabelece novidade nem uma prova nova.
