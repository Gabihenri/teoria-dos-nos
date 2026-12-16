# AH.6 — revisão de implementação e protocolo de perfil

**Branch:** `experimental/ah6-joint-kernel-profiling`  
**Base de código inspecionada:** `scripts/borromean_stage583cz3ah6_global_joint_census.cpp` e `scripts/borromean_stage583cz3ah3_pair_census.hpp`.

## 1. Estado efetivo do código

A inspeção do laço de produção confirmou que, antes do censo AH.6, o enumerador já mantém:

- `ph[cq]`: histograma marginal de assinatura, 5 posições (`uint16_t`);
- `pph[cq]`: histograma marginal de padrão, 8 posições (`uint16_t`);
- `rs` e `cs`: cópias ordenadas por `(row,col)` e `(col,row)` para cada path-pair;
- offsets `po` que delimitam cada path-pair.

Mas o AH.6 ainda chama `packed_pair_state_census_sorted(...)` para cada join. Essa função percorre os dois slices para reconstruir os histogramas conjuntos de 32 estados, percorre grupos compartilhados de linha e coluna e faz merge de coordenadas exatas. Portanto, as marginais `ph` e `pph` não substituem o histograma conjunto; multiplicá-las seria incorreto porque destruiria a associação entre assinatura e padrão.

Também foi confirmado que `ah_kernel_ns` é inicializado em zero e não recebe atualização no caminho observado. Qualquer métrica de tempo do kernel derivada desse acumulador é inválida/placeholder e não pode ser usada como benchmark.

## 2. Decisão de arquitetura para o fast path

Não construir matrizes densas de 32 contagens por grupo. O número de path-pairs é da ordem de 41 milhões; uma estrutura densa por grupo teria custo de memória proibitivo.

A primeira implementação deve usar estruturas esparsas e compactas, com cache restrito ao componente:

1. Histograma conjunto por path-pair: lista de pares `(state:uint8, count:uint16 ou uint32)` apenas para estados presentes. A largura do contador só será reduzida a `uint16` após provar limite máximo e ausência de overflow para todos os slices; caso contrário usar `uint32`.
2. Grupos por linha e coluna: chaves ordenadas e ranges contíguos nos slices já ordenados; não duplicar os registros `packed`.
3. Histograma de cada grupo sob demanda, com cache LRU ou cache de componente limitado por orçamento explícito de bytes. Não reter grupos raros indefinidamente.
4. Coordenadas exatas: continuar usando merge ordenado entre slices como referência inicial; só cachear se perfil mostrar que esse passo domina.
5. Exclusões de endpoints: obter o histograma admissível como total − grupo da linha proibida − grupo da coluna proibida + interseção exata. Aplicar a mesma correção às interseções compartilhadas entre os dois path-pairs.

Esta é uma hipótese de implementação, não uma prova de que a cache caberá em memória. O perfil deverá medir bytes reais por entrada e pico RSS.

## 3. Instrumentação obrigatória antes do fast path

Adicionar um modo de perfil amostral com limite explícito de joins e sem exigir o censo integral. Em uma amostra estratificada, medir separadamente:

- construção do histograma conjunto dos dois slices;
- exclusão dos endpoints proibidos;
- interseções por linha;
- interseções por coluna;
- interseção exata e inclusão-exclusão;
- classificação D8 × holonomia;
- bytes de cache, hits, misses e pico RSS.

Registrar para cada join `|A|`, `|B|`, quantidade de estados não nulos, grupos por linha/coluna e decomposições resultantes. Amostrar por quantis de tamanho dos slices e por componente, não apenas os primeiros joins da enumeração.

## 4. Teste diferencial

Para cada caso determinístico e aleatório, comparar:

- `PairStates` 32×32 do kernel de referência e do fast path, célula a célula;
- tabela 30×2 após `classify`, célula a célula;
- resultados contra `direct_oracle` em instâncias pequenas;
- casos de múltiplos registros na mesma coordenada, mesma linha, mesma coluna, estados repetidos e endpoints proibidos coincidentes com interseções.

Não aceitar somente igualdade de totais ou marginais. O teste deve preservar cada célula.

## 5. Portão para execução

Fases: perfil amostral → fast path esparso → testes diferenciais → benchmark pareado em joins reais → lote de 100 mil joins → estimativa de memória/tempo com margem → censo integral único.

Até passar por todas as fases, não alterar o kernel de referência, não iniciar censo integral e não promover a extensão para `main`.

## 6. Limites

Nenhum fast path foi implementado nesta revisão e nenhum ganho foi medido. O resultado desta etapa é uma inspeção de código mais precisa: identifica os dados marginais que já existem, o trabalho repetido real, a métrica `ah_kernel_ns` sem instrumentação e o risco de memória de uma cache densa. A associação palavra–holonomia continua não calculada.