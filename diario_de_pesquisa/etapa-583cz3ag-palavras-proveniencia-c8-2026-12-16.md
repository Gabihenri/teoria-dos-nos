# Etapa 583-CZ.3-AG — palavras de proveniência L/R nos ciclos C8

**Data:** 16/12/2026  
**Estado:** implementação em validação; CI 49775182562 executa a versão com inclusão-exclusão exata de vértices compartilhados. A execução 49774395254 falhou na compilação por escopo do acumulador; a 49774476290 corrigiu o escopo, mas antecedeu a correção combinatória de compartilhamento de linhas/colunas e não pode homologar o resultado.

## 1. Pergunta

A etapa AF demonstrou que cada aresta não nula da matriz CC tem proveniência exclusiva L ou R: o coeficiente vem de exatamente um dos dois somatórios. A etapa AG testa como essas marcas binárias se distribuem ao longo dos oito lados de cada ciclo C8 contado pelo censo anterior.

## 2. Palavra de um ciclo

Para a representação do ciclo usada pelo censo C8, a sequência de arestas é:

`c1 — rm — cm — r1 — c2 — rm2 — cm2 — r2 — c1`.

A palavra L/R é formada pelas três arestas do primeiro caminho de comprimento três, pela aresta de junção, pelas três arestas do segundo caminho e pela aresta de fechamento. Codifica-se L=0 e R=1. Cada palavra binária de comprimento oito é reduzida à menor representante de sua órbita sob rotações e reversão (ação diedral D8).

## 3. Método computacional

O programa `scripts/borromean_stage583cz3ag_c8_provenance_words.cpp` reutiliza o censo exato de caminhos, pares de extremidades e junções da etapa 583-CZ.3-X. O arquivo de proveniência AF é lido em paralelo ao arquivo canônico de equações, verificando para cada registro os identificadores de linha/coluna e o coeficiente final. A marca L/R é incorporada à codificação compacta de cada caminho de comprimento três.

Para cada junção candidata, as frequências dos oito padrões de caminho são corrigidas primeiro pela exclusão exata de caminhos que contêm os vértices extremos proibidos. Em seguida, o produto dos histogramas dos dois caminhos recebe inclusão-exclusão por linhas e colunas internas compartilhadas, com adição de volta da interseção (mesmo par linha-coluna), reproduzindo a regra de admissibilidade do censo C8 original. O código também constrói uma matriz agregada de frequências dos pares de padrões e a corrige por inclusão-exclusão. As frequências válidas são então combinadas com as duas arestas de junção, canonicalizadas sob D8 e acumuladas globalmente.

O total de decomposições deve reproduzir 629.743.355.272; cada ciclo C8 deve aparecer quatro vezes no esquema de decomposição já auditado, de modo que o total após divisão por quatro deve ser 157.435.838.818. O código exige essas identidades e a divisibilidade por quatro de cada classe de palavra canônica.

## 4. Limites

Esta primeira etapa classifica a palavra L/R sem ainda condicionar a distribuição pela holonomia quadrática `{1,4}` ou `{2,3}`. Portanto, não pode explicar por si só a dominância entre essas classes. A etapa seguinte deverá cruzar (palavra diedral, classe de holonomia) e procurar uma regra estrutural ou um contraexemplo.

A palavra depende da apresentação matricial e da rotulagem CC. Não é apresentada como invariante topológico do enlace nem como dado de multicurvas de Khovanov de KWZ.

## 5. Execução e homologação

- Script: `scripts/borromean_stage583cz3ag_c8_provenance_words.cpp`.
- Workflow: `.github/workflows/verify-stage583cz3ag.yml`.
- Execução inicial, falha de compilação por escopo: `49774395254`.
- Execução intermediária, sem a inclusão-exclusão dos pares de caminhos: `49774476290` (não homologável).
- Execução atual, com inclusão-exclusão por linhas/colunas e verificações diretas parciais: `49775182562`.
- A homologação dependerá da conclusão bem-sucedida, da inspeção do JSON e da confirmação dos totais. Até lá, não há contagens de palavras homologadas.

## 6. Auditoria complementar do oráculo e pendências

A inspeção linha a linha do código da execução 49775182562 refinou o alcance das verificações independentes. O oráculo direto dos primeiros 10.000 joins compara os quatro bins de holonomia obtidos pela convolução com a enumeração direta e compara, separadamente, as oito marginais de padrões L/R de cada caminho. **Ele não compara a matriz conjunta completa 8×8 de pares de padrões com uma enumeração direta independente.** Portanto, não se deve descrever o teste atual como validação direta da matriz conjunta; a conferência de marginais não implica a conferência de todas as associações.

Havia também uma inconsistência editorial no JSON produzido pelo executável: o campo `stage` continha `583-CZ.3-X-full-componentwise-C8-distribution`, embora este programa seja da AG. O código foi corrigido no commit `499531c9e9b2372bb7dcfe3173e7e136461db4a7`, que também acrescenta uma comparação direta, para os primeiros 1.000 joins do oráculo, de todas as 64 células da matriz conjunta 8×8 de padrões L/R. Essa enumeração direta compara os dois caminhos após a remoção dos extremos proibidos e exclui pares que compartilham linha ou coluna. A execução 49775182562 foi iniciada com o código anterior e não pode, por si só, certificar essas correções. A nova execução CI `49775946293`, disparada pelo commit corrigido `499531c9e9b2372bb7dcfe3173e7e136461db4a7`, já iniciou; no último exame, estava reconstruindo a proveniência AF antes da compilação e do censo corrigido.

Assim, a execução atual permanece útil para avaliar o censo agregado e as marginais. A homologação da distribuição conjunta L/R depende agora da conclusão bem-sucedida da nova execução CI, incluindo o oráculo direto 8×8, da conferência dos totais e da inspeção do rótulo `stage` no JSON. Nenhum resultado da AG deve ser promovido a fato homologado antes dessas verificações.
