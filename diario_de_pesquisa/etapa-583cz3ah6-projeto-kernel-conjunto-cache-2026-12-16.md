# AH.6 — projeto do kernel conjunto com histogramas reutilizáveis

**Branch:** `experimental/ah6-joint-kernel-profiling`  
**Base:** `experimental/ah6-component-joint-census` em `800c3a8bdc220aaa659cb2c38d623b2ae6f757ce`  
**Estado:** desenho de otimização; ainda não é implementação validada nem substitui o kernel AH.3.

## 1. Diagnóstico estrutural

O caminho AH.6 chama `ah3::packed_pair_state_census_sorted(...)` dentro do laço de cada join. A função é allocation-free, mas para cada chamada:

1. percorre novamente os dois slices para construir histogramas de 32 estados `(assinatura, padrão)`;
2. percorre os slices ordenados por linha para reconstruir grupos e calcular produtos externos das interseções;
3. repete o processo por coluna;
4. faz merge por coordenada exata;
5. executa inclusão-exclusão célula a célula.

Em paralelo, o laço AG já calcula `ph` (histogramas de assinatura), `pph` (histogramas de padrão), além de ordenações por linha e coluna. O AH.6 atual não reutiliza essas estruturas para construir o histograma conjunto de 32 estados; portanto repete trabalho que o laço já realizou parcialmente.

## 2. Reformulação exata

Para cada path-pair `p`, definir `H_p[s,b]`, com `s∈{1,2,3,4}` e `b∈{0,…,7}`, depois das exclusões de endpoints internos do join. A tabela admissível do join é:

`J[(s,b),(t,c)] = H_A[s,b] H_B[t,c] − R[(s,b),(t,c)] − C[(s,b),(t,c)] + E[(s,b),(t,c)]`,

onde `R` soma produtos de histogramas por linha compartilhada, `C` por coluna compartilhada e `E` corrige a interseção exata linha-coluna. A classificação final em D8 × holonomia continua sendo feita pela mesma transformação AH.3, sem alterar a definição.

## 3. Otimização candidata — cache local por path-pair

Construir uma estrutura compacta por path-pair com:

- histograma total `H[s,b]` (32 contagens);
- grupos esparsos por linha, cada um com histograma 32;
- grupos esparsos por coluna, cada um com histograma 32;
- grupos por coordenada exata, se multiplicidade maior que um.

Como os caminhos são fixos durante o processamento de um componente, esses grupos podem ser construídos uma vez por componente, e não uma vez por join. Para um join, aplicar os dois endpoints proibidos removendo os grupos de linha/coluna correspondentes, com a interseção exata adicionada de volta. Para as correções entre os dois path-pairs, intersectar as chaves ordenadas e acumular produtos externos dos histogramas.

### Cuidado essencial

Não armazenar uma matriz densa 32×32 por cada join nem pré-computar todas as combinações de pares de path-pairs: isso explodiria memória. A cache deve armazenar apenas dados por path-pair e ser limitada ao componente atual. Medir bytes por path-pair e pico RSS antes de ampliar.

## 4. Plano de implementação e aceitação

**P0 — perfil real:** instrumentar uma amostra estratificada de joins do componente, com tempo separado para histogramas totais, interseções por linha, por coluna, exatas e classificação; reportar distribuição de tamanhos `|A|`, `|B|`, número de grupos compartilhados, joins/s e pico RSS.

**P1 — referência:** preservar `packed_pair_state_census_sorted` como oráculo de produção e comparação. Criar testes determinísticos e aleatórios para listas com coordenadas repetidas, múltiplos estados, endpoints proibidos e interseções por linha/coluna/exata.

**P2 — fast path:** implementar kernel alternativo `packed_pair_state_census_cached` que consome histogramas e grupos pré-computados. Em cada caso de teste, exigir igualdade exata das 32×32 células antes de `classify` e igualdade exata das 30×2 células depois de `classify`.

**P3 — benchmark pareado:** rodar referência e fast path sobre os mesmos joins reais, estratificados por tamanho. Não comparar execuções em máquinas ou configurações distintas sem registrar os metadados. Publicar throughput, aceleração, memória adicional e taxa de cache hit.

**P4 — amostra ampliada:** somente se P2 for exato e P3 demonstrar ganho sustentável, executar lote real de pelo menos 100 mil joins e reconciliar marginais com AG. A extrapolação de custo será calculada usando a distribuição observada de tamanhos, não uma média única.

**P5 — censo integral:** autorizado apenas após estimativa de tempo/memória com margem operacional, execução única e possibilidade de checkpoint/reinício por componente.

## 5. Critérios matemáticos invariantes

- Exclusões dos endpoints internos idênticas ao AH.3.
- Exclusão de pares com mesma linha ou mesma coluna entre os dois caminhos.
- Correção de inclusão-exclusão `total − linha − coluna + interseção exata` sem dupla subtração.
- Preservação do estado `(assinatura, padrão)` em 32 classes; não fatorar em marginais separadas.
- Mesma canonicalização D8 e mesma classificação de holonomia em F5.
- Divisibilidade por quatro, total bruto, marginais AG e reconciliação por componente/global.

## 6. Limite atual

Nenhum ganho de desempenho foi medido ainda. Esta branch contém apenas o plano técnico e o protocolo de aceitação. O kernel de referência permanece inalterado; nenhuma execução integral deve ser iniciada a partir desta branch até haver implementação e benchmark pareado.