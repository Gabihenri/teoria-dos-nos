# Etapa 583-CZ.3-AH.1 — protocolo exato para o censo conjunto palavra L/R × holonomia

**Data:** 16/12/2026  
**Estado:** protocolo matemático-computacional especificado; implementação e CI ainda não iniciadas. Nenhuma tabela conjunta ou associação empírica é declarada nesta etapa.

## 1. Pergunta e unidade de análise

A etapa AG homologou separadamente o histograma das palavras de proveniência L/R e o histograma das classes de holonomia dos ciclos C8. As duas marginais não determinam sua distribuição conjunta. Em particular, não é válido inferir uma tabela palavra × holonomia multiplicando ou combinando os histogramas marginais.

A AH calculará, para cada ciclo C8 contado na matriz CC rotulada, o par
\[
(w,h)\in \mathcal W_{D_8}\times\bigl\{\{1,4\},\{2,3\}\bigr\},
\]
onde \(\mathcal W_{D_8}\) é o conjunto de classes canônicas de palavras binárias de comprimento oito sob rotações e reversão. O resultado esperado é uma tabela conjunta com 30 classes binárias possíveis sob D8 (incluindo classes de frequência zero) e duas classes de holonomia; a AG observou 16 classes ocupadas, sem pressupor independência.

## 2. Informação que precisa ser preservada

Na codificação da AG, cada caminho simples de comprimento três carrega:
- uma assinatura \(s\in\mathbb F_5^*\), calculada a partir dos três rótulos de aresta;
- um padrão de proveniência \(p\in\{0,1\}^3\), com L=0 e R=1.

Para cada caminho e cada par de extremos proibidos, o enumerador deve preservar o histograma conjunto
\[
H(s,p),\qquad s\in\mathbb F_5^*,\quad p\in\{0,1\}^3.
\]
São 32 células por caminho (quatro assinaturas não nulas e oito padrões). Preservar apenas \(H_s\) e \(H_p\) separadamente perde a dependência entre a assinatura algébrica e a proveniência dentro do próprio caminho.

A correção de admissibilidade deve ser feita no espaço conjunto: remover os caminhos que contêm os extremos opostos proibidos; subtrair os produtos correspondentes aos caminhos que compartilham uma linha interna; subtrair os que compartilham uma coluna interna; e adicionar de volta a interseção que compartilha simultaneamente a linha e a coluna (o mesmo par interno). Cada operação deve atuar sobre as células conjuntas, não sobre marginais isoladas.

## 3. Combinação dos dois caminhos

Para cada junção orientada, sejam \((s_1,p_1)\) e \((s_2,p_2)\) os estados dos dois caminhos, e sejam \(e_{12},e_{21}\in\mathbb F_5^*\) os rótulos das duas arestas de junção. A holonomia do ciclo é calculada pela convenção já usada e auditada na AG:
\[
h=s_1s_2(e_{12}e_{21})^{-1}\pmod 5.
\]
A classe quadrática é \(\{1,4\}\) se \(h\) é quadrado não nulo em \(\mathbb F_5\), e \(\{2,3\}\) caso contrário.

A palavra de oito bits é montada na ordem dos oito lados do ciclo: três bits do primeiro caminho, bit da primeira aresta de junção, três bits do segundo caminho e bit da aresta de fechamento. A palavra é então canonizada sob \(D_8\), exatamente como na AG. Cada célula conjunta recebe a multiplicidade do par de estados, classificada simultaneamente por \(w\) e pela classe de \(h\).

## 4. Contagem e normalização

O enumerador de decomposições conta cada ciclo C8 quatro vezes, segundo a convenção combinatória validada nas etapas anteriores. A tabela bruta palavra × classe deve, portanto, ser acumulada em decomposições e normalizada por quatro. A implementação deve exigir divisibilidade por quatro **em cada célula conjunta**, e não apenas no total global. Deve também verificar:
- soma de todas as células brutas = 629.743.355.272;
- soma de todas as células normalizadas = 157.435.838.818;
- soma das colunas = os totais globais de holonomia homologados na AG: 98.306.121.241 e 59.129.717.577;
- soma das linhas = o histograma de palavras homologado na AG, célula por célula.

Qualquer falha de reconciliação bloqueia a homologação.

## 5. Oráculos independentes

O teste direto deve enumerar pares de caminhos admissíveis, sem reutilizar a convolução nem a inclusão-exclusão que estão sendo verificadas. Para os primeiros 1.000 joins, comparar todas as células da distribuição conjunta refinada por palavra e classe de holonomia (e, antes da agregação, os estados de assinatura × padrão), excluindo extremos proibidos e pares que compartilham linha ou coluna. Ampliar a amostra de validação se o custo permitir. A comparação das marginais, sozinha, não é suficiente.

Além do oráculo, a CI deverá testar casos pequenos sintéticos com:
1. nenhuma interseção interna compartilhada;
2. somente linha compartilhada;
3. somente coluna compartilhada;
4. o mesmo par linha-coluna compartilhado;
5. combinação de estados distintos com a mesma classe quadrática, e estados com classes diferentes.

## 6. Análises posteriores, somente após a tabela ser homologada

A partir da tabela conjunta serão calculados:
- \(P(h\mid w)\) e \(P(w\mid h)\);
- entropias condicionais e informação mútua;
- qui-quadrado ou medida equivalente de dependência, acompanhado de tamanho de efeito e interpretação adequada à natureza de censo finito;
- concentração por palavra e por componente;
- estabilidade das associações entre componentes e análises de sensibilidade à exclusão de componentes dominantes.

Como o conjunto é um censo da matriz fornecida, testes de significância amostral não devem ser apresentados como se os ciclos fossem observações independentes. A análise deve priorizar tamanhos de efeito, decomposição por componente e robustez. Nenhuma associação será interpretada como causalidade.

## 7. Limites científicos

A palavra L/R depende da apresentação matricial e da rotulagem CC. A classe de holonomia é definida pela estrutura algébrica rotulada sobre \(\mathbb F_5\). Mesmo uma associação perfeita entre ambas será uma propriedade desta construção e desta apresentação, salvo prova adicional de invariância sob mudanças admissíveis de apresentação. Não se afirma que a palavra seja invariante topológico nem que corresponda a dados de multicurvas de Khovanov de KWZ.

**Critério de conclusão:** implementação conjunta, CI aprovada, artefato JSON auditado, reconciliação exata com as duas marginais da AG e oráculo direto independente sem divergências. Até então, AH permanece aberta e não há resultado conjunto homologado.
