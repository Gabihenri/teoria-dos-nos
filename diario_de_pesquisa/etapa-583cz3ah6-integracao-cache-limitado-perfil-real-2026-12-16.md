# AH.6 — integração do cache limitado e perfil em joins reais

**Branch:** `experimental/ah6-joint-kernel-profiling`  
**Escopo:** instrumentação experimental; nenhuma alteração em `main`.

## 1. Cache local ao componente

O header `scripts/borromean_stage583cz3ah6_cached_kernel.hpp` recebeu:

- estimativa explícita das capacidades dos vetores e histogramas retidos;
- `ComponentCache`, LRU limitado por orçamento em bytes;
- proteção contra expulsar objetos ainda em uso por uma consulta;
- bypass sem retenção quando um objeto excede o orçamento ou não há espaço recuperável;
- contadores de hits, misses/builds, expulsões, bytes retidos e pico;
- adaptador `census_slices`, que recebe IDs dos path-pairs, offsets e os arrays ordenados reais `rs/cs`.

O orçamento de perfil configurado é 64 MiB por componente. O cache não é global e é destruído ao fim do componente.

## 2. Testes

O teste `scripts/tests/test_stage583cz3ah6_cached_kernel.cpp` mantém os 501 casos diferenciais 32×32 e 30×2 e adiciona verificações de:
- reutilização de dois path-pairs por IDs estáveis;
- hits sem reconstrução em uma segunda consulta;
- bypass quando o orçamento é menor que o objeto.

CI run `49793076106` concluiu com sucesso; log registra: `501 differential cases passed (32x32 and 30x2); bounded cache reuse/bypass passed.`

## 3. Modo de perfil em joins reais

O enumerador `scripts/borromean_stage583cz3ah6_global_joint_census.cpp` ganhou a opção:

```bash
program equations.jsonl edge-provenance.jsonl --profile-real 8
```

Ela percorre até 128 componentes não vazios e amostra até oito joins reais por componente. Para cada join, mede referência e cache sobre os mesmos slices, exige igualdade de todas as 1.024 células 32×32 e igualdade da classificação 30×2. O tempo do cache inclui construção sob demanda. O modo não executa nem declara o censo global: termina após a amostra e emite JSON de perfil.

O perfil agrega contagens de componentes/joins, tempos de referência e cache, hits/misses/expulsões, pico de cache por componente e estatísticas dos tamanhos dos slices.

## 4. CI e execução real

- CI de compilação do enumerador, testes diferenciais, cache limitado e benchmark: run `49793658780`, conclusão success.
- Workflow de dados reais: `.github/workflows/verify-stage583cz3ah6-real-profile.yml`.
- Primeira execução do perfil: run `49793398311`. A reconstrução dos dados e a compilação concluíram; o programa de perfil retornou sem erro, mas a validação do arquivo falhou por um terminador de linha JSON serializado como texto literal (`\\n`). Nenhum artefato foi publicado nessa tentativa.
- Correção: o emissor agora termina o JSON com newline real; commit `88a80c899237b219f004afb8bc6b628a9602bf7e`.
- Reexecução: run `49793658833`, em andamento na etapa de reconstrução da proveniência quando este registro foi atualizado. Ainda não há resultado numérico real homologado.

## 5. Resultado do primeiro perfil real

Artefato do run `49793658833`: `borromean-stage583cz3ah6-real-join-cache-profile`, ID `16997577981`, SHA-256 `67282b53d7280d050139d257890d8a784f32d7bfba37cffd7cfda116a870ce90`.

- 128 componentes iniciais por ordem crescente da raiz;
- 1.024 joins comparados exatamente;
- referência: 1.936.376 ns;
- cache, incluindo construção: 3.539.362 ns;
- razão referência/cache: 0,5471 (cache cerca de 1,83× mais lento);
- 768 hits, 1.280 misses/builds, zero expulsões;
- pico contabilizado por componente: 10.800 bytes;
- slice A: mínimo 1, máximo 2, média 1,21094 registros;
- slice B: mínimo 1, máximo 40, média 4,12891 registros.

Todas as comparações 32×32 e classificações 30×2 passaram, pois o processo de perfil concluiu com código zero; a primeira execução não publicou artefato porque o JSON tinha um terminador literal `\\n`, corrigido no commit `88a80c899237b219f004afb8bc6b628a9602bf7e`.

Interpretação: o recorte inicial é composto por slices muito pequenos e mostra que construir cache para esses joins não compensa. Ele não representa a distribuição global nem refuta possível ganho em slices grandes.

## 6. Ajuste adaptativo em avaliação

- `census_slices` agora encaminha ao kernel de referência slices com menos de 64 registros combinados e contabiliza fallback, evitando construir cache onde a amostra mostrou custo desnecessário.
- O perfil foi alterado para selecionar os 64 componentes com maior número de colunas, em vez dos primeiros componentes por raiz, para investigar slices maiores.
- O teste inclui verificação do fallback pequeno; os testes de cache reutilizado passam explicitamente limiar zero para isolar esse comportamento.
- CI da versão corrigida do teste e compilação do enumerador: run `49794103929`, conclusão success; log confirma 501 casos diferenciais, reutilização/bypass e fallback pequeno aprovados.
- Perfil dos maiores componentes: run `49794074966`, ainda em execução durante esta atualização.

## 5. Limites e critérios

A amostra usa os primeiros joins encontrados em cada um dos primeiros componentes por ordem de raiz, não uma amostra aleatória nem uma estratificação representativa do censo inteiro. O resultado serve para validar integração e obter observações reais iniciais, não para extrapolar runtime global. O pico registrado contabiliza capacidades retidas do cache, não RSS completo.

Não substituir o kernel de referência no censo completo, não promover a branch e não inferir aceleração global antes de analisar distribuição de tamanhos, reutilização, expulsões e memória real.

## 6. Segunda amostra real: componentes maiores e slices pequenos

Run `49794074966`, artefato `16996552408`, SHA-256 do ZIP `9900b3099d1ebcc73f08b0e74b63731995f7dc1deaf74ee7dd1354f7c11fa473`.

A amostra foi ordenada pelos componentes com maior número de colunas; 64 componentes e 512 joins:
- colunas por componente: mínimo 1.720, máximo 49.281, média 3.931,42;
- slices A: mínimo 1, máximo 2, média 1,01172;
- slices B: mínimo 1, máximo 40, média 1,50195;
- todos os 512 joins usaram o fallback (512 fallback; zero hits, zero builds, zero expulsões);
- tempo referência 1.198.108 ns; caminho com fallback 857.435 ns; razão 1,39732.

A amostra não mede benefício de cache, porque não admitiu nenhum objeto. Ela mostra que até em componentes grandes os primeiros joins amostrados têm slices minúsculos. A diferença temporal de sub-milissegundos é sensível a ruído e não deve ser tratada como aceleração.

## 7. Experimento controlado com admissão forçada

Commit `a330b3d6ae901abca14e81faf55041cce21e9d91` altera somente a chamada do perfil para usar limiar zero, forçando a construção do cache mesmo para slices pequenos. Isso permite medir a frequência real de reutilização e o custo de construção sem confundir a medição com fallback.

Execuções:
- CI diferencial/compilação/benchmark: run `49796283030`, ainda em andamento na última consulta; compilação do teste, teste diferencial e compilação do enumerador concluíram com sucesso.
- Perfil real: run `49796283020`, ainda em reconstrução de proveniência na última consulta.

Nenhum resultado do experimento de admissão forçada foi homologado até a publicação do artefato. Não integrar o cache ao censo principal antes desse resultado.

## 8. Fast path exato para slices pequenos

A evidência das duas amostras reais mostrou que os pares consultados são muito pequenos: na amostra de 512 joins, o primeiro slice tinha 1–2 registros e o segundo 1–40. O kernel geral de inclusão-exclusão construía histogramas e percorria grupos ordenados para um problema que, nesses tamanhos, admite enumeração direta.

Foi introduzido em `scripts/borromean_stage583cz3ah3_pair_census.hpp`:
- `packed_pair_state_census_direct_sorted(...)`: enumera os pares de registros dos dois slices, filtra os quatro endpoints proibidos e descarta igualdade de linha ou coluna; acumula diretamente nas 1.024 células 32×32;
- `packed_pair_state_census_sorted_general(...)`: preserva, sem alteração algorítmica, o kernel anterior de inclusão-exclusão;
- `packed_pair_state_census_sorted(...)`: despacha para o kernel direto quando o produto dos tamanhos dos slices é no máximo 256; caso contrário, usa o kernel geral.

O limiar 256 cobre o máximo de 80 pares observado na amostra real, com margem. Não é uma constante universal: deverá ser reavaliado se a distribuição de tamanhos mudar.

### Equivalência e CI

- 501 casos diferenciais determinísticos/aleatórios com comparação célula a célula entre o despachante (direto ou geral) e o kernel geral; classificação 30×2 e cache também comparados.
- CI run `49796660099` e run `49796807217`: sucesso.
- Benchmark sintético com 512 pares de slices de forma semelhante à amostra real, 200 repetições:
  - kernel geral: 240,096 ms;
  - kernel direto: 11,3692 ms;
  - aceleração observada: 21,118×.
- Benchmark antigo de slices grandes continua registrando vantagem do cache em consultas repetidas; não representa o padrão dos joins reais amostrados.

### Comparação pareada nos mesmos 512 joins reais

Run `49796642713`, commit `3af68c9de45bedbae68a2e5993b4680f240c6649`, artefato `16998319820`, digest ZIP `0840e5a55ed4419fd274a74420c0d0c5c206b0c06a23c6831b226c199c6f7f04`.

- Kernel direto (referência atual): 119.298 ns no total.
- Cache com admissão forçada, incluindo construção: 2.844.162 ns.
- Razão direta/cache: 0,0419449; cache aproximadamente 23,84× mais lento.
- Hits 384, construções 640, sem expulsões; pico de memória retida 10.800 bytes.
- Distribuição dos slices idêntica à amostra anterior: A média 1,01172, B média 1,50195, máximos 2 e 40.

Na execução anterior, antes do fast path, o kernel geral consumiu 1.158.028 ns para os mesmos 512 joins. A nova medição direta foi cerca de 9,71× menor nesse recorte. Os tempos são microbenchmarks de uma amostra pequena e não devem ser convertidos em previsão de aceleração do censo completo; a igualdade exata das tabelas é o resultado de correção central.

## 9. Decisão técnica atualizada

1. Manter o cache esparso como experimento e benchmark de workload com slices grandes/repetidos; não o usar no censo real atual.
2. Adotar o despacho direto para produtos de slices até 256 no ramo experimental do AH.6; preservar o kernel geral como caminho para casos maiores e como oráculo diferencial.
3. Antes de qualquer promoção para `main`, ampliar a amostra de joins por componente e incluir distribuição de produtos `|A|×|B|`, para confirmar que o limiar cobre a massa real e não cria regressões nos casos maiores.
4. O censo AH.6 integral continua bloqueado até análise de custo total, memória e execução sustentável. Nenhum resultado global novo foi produzido por estes perfis.

## 10. Teste explícito da fronteira de despacho

Foi acrescentado teste para os produtos exatos 256 (16×16, ramo direto) e 272 (17×16, ramo geral), ambos comparados célula a célula ao kernel geral e ao kernel cacheado. CI run `49797109635` concluiu com sucesso: teste diferencial, compilação do enumerador, compilação do benchmark e execução do benchmark.

## 11. Amostragem estratificada por tamanho de componente

A seleção anterior dos 64 maiores componentes podia super-representar a cauda superior. O modo de perfil agora ordena todos os componentes não vazios por número de colunas e seleciona 64 posições igualmente espaçadas nessa ordem, cobrindo a distribuição de tamanhos em vez de tomar apenas os maiores. Em cada componente selecionado, continuam sendo examinados até oito primeiros joins encontrados; portanto, a amostra é estratificada por tamanho de componente, mas ainda não é aleatória por join.

- CI de testes, compilação e benchmark: run `49797264981`, sucesso.
- Benchmark repetido no mesmo perfil sintético de slices pequenos: kernel geral 285,800 ms; direto 18,8275 ms; aceleração 15,1799×. A variação em relação à primeira execução (21,118×) confirma que o valor exato depende do ambiente; ambas sustentam a vantagem do caminho direto no workload sintético pequeno.
- Perfil estratificado em dados reais: run `49797264975`, ainda em reconstrução de proveniência na última consulta. Aguardando artefato antes de registrar qualquer conclusão sobre distribuição real.

### Resultado do perfil estratificado

Run `49797264975`, commit `b693da7f6982cbf7a998cebe1dde95065dd9eaee`, artefato `16998623588`, digest ZIP `a725f37c05bfbcfe186883937ad2f1016a41895707a3aa9c1eb72bf1adc2ca73`.

- 55 componentes não vazios efetivamente amostrados (de até 64 posições estratificadas); 324 joins reais.
- Tamanho dos componentes em colunas: mínimo 3, máximo 49.281, média 904,036.
- Slice A: média 1,01852, máximo 2; slice B: média 1,27469, máximo 40.
- Kernel direto: 23.828 ns; cache forçado, incluindo construção: 624.242 ns.
- Razão direto/cache: 0,0381711; cache cerca de 26,2× mais lento.
- Cache: 270 hits, 378 construções, zero expulsões; pico retido 10.800 bytes.
- CI de testes/benchmark no mesmo commit: run `49797264981`, sucesso.

O recorte cobre componentes desde 3 até 49.281 colunas, reduzindo o viés de selecionar apenas os maiores. Ainda assim, são os primeiros joins encontrados em cada componente selecionado, e não uma amostra aleatória de todos os joins. A conclusão sustentada é mais limitada e robusta: nas fatias efetivamente observadas nesse desenho estratificado, os slices continuam minúsculos e o cache não compensa seu custo. Não extrapolar o fator 26,2× ao censo completo.

## 12. Amostragem interna de joins por fatias de caminhos

A amostragem anterior selecionava os primeiros oito joins encontrados em cada componente. Isso podia concentrar observações em poucas fatias iniciais, mesmo após estratificar os componentes por tamanho.

O profiler agora seleciona até oito índices de fatias `pi` igualmente espaçados no conjunto ordenado de caminhos do componente. Para cada fatia selecionada, registra o primeiro join admissível encontrado e não adiciona outros joins daquela mesma fatia. Assim, a amostra cobre o eixo interno de caminhos em cada componente, mantendo limite de até oito joins por componente. O procedimento é determinístico e não aleatório; não deve ser descrito como amostragem probabilística nem como amostra uniforme de todos os joins.

- O teste diferencial e a compilação do profiler passaram no run `49797672402` (501 casos, fronteira de despacho 256/272, classificação 30×2).
- Benchmark sintético desse run: 512 pares de slices, 200 repetições; kernel geral 198,000 ms, direto 9,12335 ms, aceleração 21,70×. É evidência sintética, não medição do censo.
- Perfis reais foram disparados nos runs `49797672282` e `49797695911` em commits consecutivos do mesmo ajuste (a alteração do rótulo do workflow também disparou o perfil). Ambos ainda estavam reconstruindo proveniência na última consulta; aguardam-se os artefatos. As execuções são redundantes e não devem ser interpretadas como réplicas estatísticas independentes.

### Resultado do perfil interno estratificado — 8 fatias por componente

Os dois workflows acionados pelos commits consecutivos concluíram com sucesso. O perfil do run `49797672282` (commit `9a365de5eff81d76fd4142fb9127b4a3b03192b1`, artifact `16999240469`, ZIP SHA256 `c18ce774bacfdae4c2ab8718731cce03fe684c40e4c83c4c709db20c5008d657`) produziu:
- 55 componentes; 198 joins;
- colunas por componente: mínimo 3, máximo 49.281, média 904,036;
- slices A: mínimo 1, máximo 4, média 1,03535;
- slices B: mínimo 1, máximo 4, média 1,04545;
- kernel direto: 18.542 ns; cache incluindo construção: 534.161 ns;
- 27 hits, 369 construções, zero expulsões; pico de cache 3.816 bytes;
- razão direto/cache 0,0347124 (cache aproximadamente 28,8× mais lento).

A segunda execução, run `49797695911` (commit `efdafd7c3541ae5c38ebe5051ad7e1b28f89d169`, artifact `16999005859`, ZIP SHA256 `a6a681d29f0f0d098f3c5051d76bcbc9a281a4a11653fe7f5bc10362a8fe0978`), repetiu exatamente 55 componentes e 198 joins; slices A média 1,03535 e B média 1,04545; direto 20.598 ns, cache 570.094 ns, 27 hits, 369 construções, pico 3.816 bytes, razão 0,0361309. As execuções compartilham praticamente o mesmo desenho e não são réplicas estatísticas independentes; a diferença de tempo é ruído de execução.

Conclusão do perfil: mesmo selecionando fatias internas igualmente espaçadas, os pares reais continuam muito pequenos. O kernel direto é claramente preferível nesse recorte; não há suporte para adotar cache. O total de 198 joins é pequeno demais para declarar o limiar 256 definitivamente calibrado.

### Ampliação da amostra

O workflow foi ampliado de 8 para até 32 fatias de caminhos por componente, mantendo seleção igualmente espaçada e até um join admissível por fatia. O objetivo é elevar a cobertura de joins por componente e observar caudas de tamanho que a amostra curta pode não ter alcançado. O próximo artefato será avaliado antes de alterar o limiar de despacho.

### Instrumentação da distribuição do produto dos slices

Adicionei ao profiler contadores explícitos para (n_A n_B): número de joins com produto até 256, número acima de 256, máximo e média do produto. A instrumentação mede diretamente a variável usada pelo despacho do kernel; evita inferir a adequação do limiar apenas a partir das médias separadas de (n_A) e (n_B). Alteração no commit `51cf487f3eb7c3b1188e9c6fc86a82788cd40123`.

Essa instrumentação ainda requer compilação e execução CI. O perfil de 32 fatias foi disparado pelo workflow no commit `f47bf41edbe0faab2ea45beed41f7ec1507c0b1c`, anterior à inclusão dos novos contadores. Portanto, o artefato dessa execução não terá a distribuição do produto. A próxima execução do workflow deverá validar a instrumentação e gerar essa distribuição. Não alterar o limiar 256 antes dessa validação.

### Perfil ampliado — 32 fatias por componente

Run `49798050530` concluiu com sucesso; artifact `16999676404`, SHA256 `2831c4fd3aabd01cecba0b0809a31725a64b0dc8ae522291aa155b1c70631c4e`. O perfil cobriu 55 componentes e 604 joins:
- slices A: mínimo 1, máximo 12, média 1,05132;
- slices B: mínimo 1, máximo 26, média 1,16887;
- kernel de referência: 82.387 ns;
- cache incluindo construção: 1.729.177 ns;
- 257 hits, 951 construções, zero expulsões; cache máximo por componente 25.552 bytes;
- razão referência/cache 0,0476452.

A ampliação aumentou a amostra de 198 para 604 joins e alcançou um produto máximo observado de 12×26 = 312, acima do limiar 256. Isso demonstra que o ramo geral não é apenas hipotético no perfil; contudo, o artefato foi produzido antes da inclusão dos contadores explícitos de produto, logo não informa quantos casos ultrapassaram o limiar. O kernel direto continua substancialmente mais rápido no agregado amostrado. A comparação agregada inclui custo de construção do cache e não deve ser tratada como benchmark universal.

A instrumentação explícita do produto foi adicionada no commit `51cf487f3eb7c3b1188e9c6fc86a82788cd40123`. O workflow diferencial/compilação correspondente concluiu com sucesso no run `49798271203`, incluindo 501 casos diferenciais, fronteira 256/272, compilação do profiler e benchmark sintético. O perfil real com a instrumentação, run `49798271107`, permanece em execução na etapa de reconstrução da proveniência; aguardar seu artefato para contabilizar produtos até/acima de 256.

Conclusão provisória: manter o despacho em 256 por ora. O perfil observado sustenta o kernel direto para a grande maioria dos slices pequenos, mas o máximo 312 mostra que é necessário preservar e testar o caminho geral para produtos maiores. Não elevar o limiar nem remover o caminho geral com base nesta amostra.

### Distribuição observada do produto dos slices — perfil real instrumentado

O run `49798271107` concluiu com sucesso. Artifact `16998779398`, SHA256 do ZIP `e8fb1a43238c286dce47ea29a41ad7f2bd437261f1e698c030fb927bf17dd900`. SHA256 do JSON interno: `c418789cd8cff32a3e31651164d15390bab8973c0d3367454f8dff1668abad59`.

A amostra estratificada contém 55 componentes e 604 joins:
- produto (n_A n_B\leq256): 603 joins (99,8344%);
- produto (n_A n_B>256): 1 join (0,1656%);
- produto máximo: 312; produto médio: 1,88245;
- slices A: mínimo 1, máximo 12, média 1,05132;
- slices B: mínimo 1, máximo 26, média 1,16887.

Tempos agregados nesta execução:
- kernel de referência com despacho direto/geral: 76.624 ns;
- cache incluindo construção: 1.473.943 ns;
- razão referência/cache: 0,0519857 (cache aproximadamente 19,24 vezes mais lento);
- 257 hits, 951 construções, zero expulsões; máximo retido por componente 25.552 bytes.

Interpretação: na amostra, o despacho direto cobre 603/604 casos, e o caminho geral é efetivamente necessário para ao menos um caso observado. Isso sustenta manter o limiar 256 e preservar ambos os caminhos. Não justifica elevar o limiar para abranger o caso 312: uma amostra de 604 joins não estabelece que os custos relativos sejam ótimos para todas as configurações. O cache continua sem vantagem prática neste perfil; não deve ser integrado ao caminho principal AH.6 por enquanto.

Ressalvas: a amostra é determinística, estratificada por tamanho do componente e por posições de fatias de caminhos; em cada fatia selecionada, retém o primeiro join admissível. Não é amostra aleatória nem censo de joins, portanto as proporções 99,8344%/0,1656% descrevem apenas os 604 casos examinados. O produto médio é baixo e sensível à seleção, não uma estimativa populacional. O run de perfil e a CI diferencial/compilação `49798271203` concluíram com sucesso.

Próximo passo: procurar deliberadamente casos de produto maior em fatias de caminhos dos componentes amostrados e comparar diretamente os tempos do kernel direto versus geral em torno e acima do limiar, sem executar o censo global. Manter AH.6 em branch experimental até uma avaliação estratificada mais abrangente.

### Auditoria de limiar com distribuição instrumentada — conclusão

O artefato do run `49798271107` confirmou a distribuição exata nos 604 joins amostrados:
- 603/604 (≈ 99,8344%) têm (n_A n_B\leq256);
- 1/604 (≈ 0,1656%) tem (n_A n_B>256);
- máximo observado 312, média 1,88245.
O único caso acima do limiar demonstra que o caminho geral não pode ser removido. A amostra, porém, não é aleatória nem exaustiva; essas proporções não são estimativas para o universo completo de joins.

### Benchmark pareado do despacho — extensão

Foi criado `scripts/benchmarks/bench_stage583cz3ah6_dispatch_threshold.cpp`, com comparação direta entre os kernels direto e geral, após validação célula a célula, para os formatos 16×16 (256), 1×257 (257), 17×16 (272), 12×26 (312), 16×32 (512), 8×64 (512) e 32×32 (1024). O benchmark usa 300 repetições por formato e checksum para impedir eliminação das computações.

O workflow `.github/workflows/verify-stage583cz3ah6-cached-kernel.yml` foi ampliado para compilar e executar esse benchmark além dos testes diferenciais existentes. Execução disparada no push do commit `91da0c449aa3641f1026617a7e9a971b6ed1209d`, run `49798668771`; na última consulta estava compilando os testes diferenciais. Não considerar o benchmark homologado até o run concluir com sucesso.

A decisão atual permanece: manter limiar 256 e ambos os caminhos; não integrar cache; não iniciar censo global AH.6.

### Primeiro benchmark pareado do limiar — CI aprovada

O run `49798668771` concluiu com sucesso. Os 501 testes diferenciais passaram; compilação do profiler e os dois benchmarks também passaram. O benchmark pareado (300 repetições por formato) mediu:
- 16×16, produto 256: direto 0,129621 ms; geral 0,723679 ms (geral 5,58× mais lento);
- 1×257, produto 257: direto 0,126962 ms; geral 0,540799 ms (4,26×);
- 17×16, produto 272: direto 0,136665 ms; geral 0,700585 ms (5,13×);
- 12×26, produto 312: direto 0,181980 ms; geral 0,655935 ms (3,60×);
- 16×32, produto 512: direto 0,277966 ms; geral 0,723211 ms (2,60×);
- 8×64, produto 512: direto 0,266307 ms; geral 0,611960 ms (2,30×);
- 32×32, produto 1024: direto 0,552327 ms; geral 0,936940 ms (1,70×).

Nesses formatos sintéticos, o direto foi mais rápido até produto 1024, inclusive acima do limiar atual. Isso não basta para elevar o limiar: o benchmark usa coordenadas sem colisões construídas e o kernel geral foi desenhado para aproveitar grupos/overlaps; produtos maiores e padrões reais podem mudar o ponto de cruzamento. Portanto, a decisão é investigar uma faixa maior, não alterar o despacho ainda.

O benchmark foi ampliado no commit `9ed8f6c5d198815e98bfaefac5d10368bf2595ab` para incluir 64×64, 128×128, 256×256 e 512×512, com número de repetições ajustado inversamente ao produto para limitar o custo. A nova CI deve medir a região de possível cruzamento sem extrapolar os resultados anteriores.

### Região de cruzamento do kernel direto/geral

O run `49798835229` concluiu com sucesso, incluindo os testes diferenciais e o benchmark ampliado. Resultados pareados (300 repetições nos sete formatos menores na execução anterior; execução atual ajustou repetições para manter aproximadamente o mesmo volume de operações):
- produtos 256–1024: direto mais rápido; razão geral/direto caiu de 3,95× em 256 para 1,59× em 1024;
- produto 4096 (64×64): geral 1,84238 ms contra direto 3,23774 ms (geral 1,76× mais rápido);
- produto 16.384 (128×128): geral 0,740994 ms contra direto 3,1363 ms;
- produto 65.536 (256×256): geral 0,312514 ms contra direto 3,08472 ms;
- produto 262.144 (512×512): geral 0,190519 ms contra direto 4,06759 ms.

A mudança de desempenho entre 1024 e 4096 indica cruzamento nessa faixa para o padrão sintético testado. O limiar 256 é conservador demais nesse benchmark, pois encaminha para o kernel geral casos em que o direto ainda vence; porém, não se deve inferir um limiar universal a partir de uma única distribuição sintética.

Foi ampliada a grade para medir produtos intermediários: 1536 (32×48), 2048 (32×64 e 16×128) e 3072 (48×64), além dos formatos existentes. Commit `b3815a4aad8a5269c7c681ee568ebfa0ca6ae88f`. A próxima CI deve delimitar a região de cruzamento. Ainda não alterar o limiar 256 até comparar os formatos e, idealmente, padrões com compartilhamento de linhas/colunas e coordenadas.

A ampliação intermediária está sendo verificada no run `49798960274` (workflow de kernel AH.6). Na última consulta, a compilação dos testes diferenciais estava em andamento; os resultados dos novos formatos ainda não estão disponíveis. Nenhuma mudança no limiar foi aplicada.

### Delimitação intermediária do cruzamento — CI aprovada

O run `49798960274` concluiu com sucesso: compilação e 501 testes diferenciais passaram; os benchmarks pareados também passaram.

Tempos agregados do benchmark ampliado:
- produto 1.024: direto 1,71239 ms; geral 3,20469 ms (direto 1,87× mais rápido);
- produto 1.536: direto 2,49994 ms; geral 3,27880 ms (direto 1,31×);
- produto 2.048, formato 32×64: praticamente empate (direto 3,09824 ms; geral 3,08857 ms);
- produto 2.048, formato 16×128: geral mais rápido (2,68018 ms contra 3,09772 ms);
- produto 3.072: geral 2,51316 ms contra direto 3,19078 ms;
- produto 4.096: geral 2,30248 ms contra direto 3,23297 ms.

O cruzamento depende da forma dos slices, não apenas do produto (n_A n_B). Em produto 2.048, dois formatos já apresentam resultados distintos. Logo, não existe base suficiente para substituir 256 por um limiar escalar universal derivado somente do produto. O atual despacho por produto é uma heurística, e qualquer mudança deve preservar correção diferencial.

A próxima investigação adiciona padrões de interseção controlados (coordenadas disjuntas, linhas compartilhadas, colunas compartilhadas e coordenadas exatas compartilhadas), para testar quanto o kernel geral se beneficia da estrutura de sobreposição. A CI aprovada não altera o despacho de produção experimental.

### Benchmark com sobreposições controladas — implementação

O benchmark `scripts/benchmarks/bench_stage583cz3ah6_dispatch_threshold.cpp` foi reestruturado para comparar quatro geometrias de interseção entre os slices:
1. `disjoint`: sem linhas/colunas compartilhadas;
2. `shared_rows`: linhas compartilhadas, colunas distintas;
3. `shared_cols`: colunas compartilhadas, linhas distintas;
4. `shared_coordinates`: coordenadas (linha,coluna) coincidentes.

Cada padrão é testado nos formatos 16×16, 32×32, 32×64, 64×64 e 128×128. Em cada caso, o kernel direto e o geral são comparados célula a célula antes da medição. O benchmark registra produto, padrão, repetições e razão temporal. A implementação está no commit `974add65321ce119b1b4e6db08b5754d1c2d6740`.

Run `49799255043` foi disparado para compilar, executar testes diferenciais e benchmarks. Na última consulta, estava na compilação dos testes diferenciais. Os tempos com sobreposição ainda não foram homologados; o limiar de despacho permanece inalterado.

### Decisão experimental: ampliar o fast path direto até produto 1.024

A bateria controlada com sobreposições foi concluída no run `49799255043` (CI success; equivalência célula a célula verificada antes de cada medição). Resultados:
- 1.024: direto mais rápido em todos os quatro padrões: disjunto (1,53×), linhas compartilhadas (2,56×), colunas compartilhadas (2,69×), coordenadas coincidentes (4,07×), razões geral/direto;
- 2.048: direto mais rápido nos padrões com sobreposição (1,37× em linhas; 1,29× em colunas; 2,01× em coordenadas), e quase empate em disjunto (geral/direto 1,027);
- 4.096: resultado dependente do padrão: geral 1,52× mais rápido em disjunto; direto 1,14× mais rápido em linhas compartilhadas; quase empate em colunas; direto 1,54× mais rápido em coordenadas coincidentes;
- 16.384: geral mais rápido em disjunto, linhas e colunas; nas coordenadas coincidentes, geral/direto=0,813, vantagem modesta para o geral.

As razões foram calculadas como tempo geral dividido pelo direto; valor acima de 1 favorece direto. A evidência sustenta um fast path direto até 1.024 para os padrões testados e mantém o kernel geral acima desse limite. Não se conclui que 1.024 seja ótimo universal, mas a escolha é mais defensável que 256: abrange todos os casos observados no perfil real instrumentado (produto máximo 312) e a faixa 1.024 teve vantagem em quatro geometrias controladas. A forma e as sobreposições continuam relevantes para produtos maiores.

Alteração experimental aplicada:
- `DIRECT_PRODUCT_LIMIT` elevado de 256 para 1.024 em `scripts/borromean_stage583cz3ah3_pair_census.hpp`;
- testes de fronteira agora cobrem 32×32=1.024 (direto) e 33×32=1.056 (geral);
- benchmark de sobreposição inclui também 33×32 para observar o primeiro ponto acima da fronteira.

Commits: `824845c80a5df125c8ff16e28c6adadff26216a1`, `c8671cd0deaa3d78bff929ca2b672b75be29bbc8`, `439828391f01bf5847486161b192973a13528318`. As CIs desses commits estão em execução na última atualização; a alteração permanece experimental até aprovação de todos os testes. Não foi alterada a branch main, nem iniciado o censo global AH.6.

A CI do despacho atualizado foi aprovada nos runs `49799497839` e `49799508401`; o benchmark ampliado com a fronteira explícita foi aprovado em `49799525221`. Os testes confirmam a nova fronteira 1.024/1.056 sem divergência. No benchmark com quatro padrões, produto 1.056 (33×32), o kernel direto ainda foi mais rápido em todos os padrões: disjunto (geral/direto 1,68×), linhas (2,15×), colunas (2,09×) e coordenadas (3,37×). Isso não significa que todo produto acima de 1.024 favoreça direto: em 2.048, o disjunto favoreceu geral, enquanto os padrões com sobreposição favoreceram direto. A heurística 1.024 permanece uma escolha conservadora até mapear formatos intermediários em todos os padrões.

### Extensão da faixa direta até 1.536 — decisão experimental revisada

O run `49799732306` concluiu com sucesso. Em quatro padrões de interseção e três formatos distintos com produto 1.536, o kernel direto venceu em todos:
- disjunto: razões geral/direto 1,06× a 1,30×;
- linhas compartilhadas: 1,26× a 1,65×;
- colunas compartilhadas: 1,22× a 1,74×;
- coordenadas coincidentes: 1,66× a 2,25×.

Em produto 2.048, a vantagem deixa de ser uniforme: para disjuntos, 16×128 favoreceu o geral (geral/direto 0,814), enquanto 32×64 e 64×32 favoreceram o direto; padrões com sobreposição também variaram, embora em geral favorecessem direto. A razão é sempre tempo geral dividido pelo direto.

Com essa evidência, a fronteira experimental foi elevada de 1.024 para 1.536, conservando o kernel geral para produtos acima. É um limiar heurístico, não ótimo universal: produto e aspecto geométrico interagem. A mudança abrange o maior produto observado na amostra real (312) com margem e mantém prudência antes da faixa 2.048, onde há cruzamento dependente da forma.

Código/testes atualizados:
- `DIRECT_PRODUCT_LIMIT=1536`;
- fronteira diferencial 48×32=1.536 (direto) versus 49×32=1.568 (geral);
- benchmark agora inclui 49×32 em cada padrão.
Commits `487be0f0a8e0689b0d2ddbf0b38d144e37ef91df`, `8b3976fb61848380f921826af87fde37780eeeab`, `6d249b2a0769662d2c52615e0a0dddea6fd556b3`. A validação CI desta nova fronteira ainda está pendente; manter a decisão como experimental.

### Revisão: produto isolado não define limiar seguro

O run `49799904678` concluiu com sucesso (501 testes diferenciais e benchmarks). A grade nova revelou uma exceção decisiva no produto 1.536:
- 48×32 e 24×64 favoreceram o direto em todos os padrões testados;
- 16×96, no padrão disjunto, favoreceu o kernel geral (geral/direto 0,828), embora os padrões com sobreposição favorecessem o direto.

Portanto, a regra escalar `product<=1536` foi rejeitada: ela encaminharia 16×96 para o direto mesmo quando o geral venceu. Isso confirma a interação entre produto e aspecto dos slices.

Nova heurística experimental shape-aware implementada:
- direto se (n_A n_B\leq1024);
- também direto se (n_A n_B\leq2048) e (min(n_A,n_B)\geq24);
- geral nos demais casos.
As comparações usam divisões inteiras para evitar overflow no teste do produto. A regra é conservadora: em 2.048, 16×128 favoreceu o geral em alguns padrões, enquanto 32×64 e 64×32 favoreceram o direto; o critério de slice mínimo encaminha 16×128 ao geral e 32×64 ao direto.

Testes de fronteira e forma foram ampliados:
- 32×32=1.024: direto;
- 24×64=1.536: direto;
- 16×96=1.536: geral;
- 32×64=2.048: direto;
- 16×128=2.048: geral;
- 33×64=2.112: geral.
O benchmark agora inclui 33×64 nos quatro padrões de sobreposição. Commits `960d1eb3c43b684c4afe420620e1c58a4eab37bc`, `e5c485f4cd230ce6e6cdaf644c28edbf671e9793`, `bab13df12a9975f3c72f9b24350a919b75bfe348`. A nova CI está pendente; não promover esta heurística para main antes da aprovação e de uma revisão dos resultados.

### CI da heurística shape-aware — aprovada

Run `49800118754` concluiu com sucesso: compilação, 501 testes diferenciais, benchmark pareado e grade de quatro padrões concluídos. A nova bateria confirmou que a decisão precisa considerar forma:
- em 1.536, 16×96 disjunto favoreceu geral (geral/direto 0,844), enquanto 48×32 e 24×64 favoreceram direto; sobreposições também alteraram a vantagem;
- em 2.048, 16×128 favoreceu geral em disjunto/linhas/colunas; 64×32 favoreceu direto nos quatro padrões; 32×64 variou, com geral ligeiramente mais rápido em disjunto nesta execução e direto nos três padrões de sobreposição;
- em 2.112, o geral venceu em disjunto, enquanto direto venceu nos padrões com sobreposição.
As razões variam entre execuções e hardware compartilhado; diferenças próximas de 1 não devem ser superinterpretadas.

A heurística shape-aware passou nos testes explícitos:
- 1.024: direto;
- 1.536 com slice mínimo 24: direto;
- 1.536 com slice mínimo 16: geral;
- 2.048 com slice mínimo 32: direto;
- 2.048 com slice mínimo 16: geral;
- 2.112: geral.
Os testes diferenciais confirmam que as 1.024 células 32×32 e a classificação 30×2 permanecem idênticas ao kernel geral nos casos de fronteira e nos 500 casos aleatórios determinísticos. A regra ainda é experimental e não foi promovida para main. O perfil real disponível anteriormente tinha produto máximo 312; assim, a heurística garante o caminho direto para todos os 604 joins amostrados, mas isso não substitui um censo global nem valida a distribuição completa.

### Auditoria direta dos dois kernels em fatias reais — protocolo instrumentado

A bateria sintética anterior passou, mas não basta para homologar a heurística. A nova rodada mede, para cada join real da amostra determinística, os três caminhos sobre os mesmos slices:
- dispatcher shape-aware;
- kernel direto;
- kernel geral.

A execução verifica igualdade célula a célula das três matrizes 32×32 e igualdade das classificações 30×2 antes de aceitar as medidas. Registra ainda quantos joins reais o dispatcher encaminha a cada kernel, além dos tempos acumulados direto/geral/dispatcher. O cache permanece apenas como comparador experimental e não participa da decisão de despacho.

Para evitar duplicação de lógica, a regra foi extraída para `packed_pair_state_uses_direct(na,nb)`, chamada tanto pelo dispatcher quanto pelo profiler. Os testes agora verificam explicitamente as decisões para slices vazios, 32×32, 24×64, 16×96, 32×64, 16×128 e 33×64, além dos testes diferenciais prévios.

Commits:
- `f7155d45c3875e649351f7ee25002a75c3d143ba`: predicado de despacho público ao profiler;
- `a695968aca897539666fcabfb12aa0209caa02a8`: testes de decisão;
- `16f55a6c4d5b7675a508a2e7a6cc5873c20e3de5`: comparação direta/geral/dispatcher em slices reais e métricas JSON.

Na última consulta, o profiler compilou com sucesso no run `49800515702`, durante a reconstrução da proveniência; os testes diferenciais compilaram e passaram no run `49800515738`, que ainda executava os benchmarks sintéticos. A nova rodada real não está concluída. Não inferir resultados até o artefato ser produzido e auditado.

O run sintético `49800515738` concluiu com sucesso após a extração do predicado de despacho. Os 501 testes diferenciais passaram e o benchmark de quatro padrões foi executado em 13 formatos, incluindo as fronteiras shape-aware. Reconfirmou-se a dependência de forma: no padrão disjunto, 16×96 e 16×128 favorecem o kernel geral; em slices com linhas/colunas/coords compartilhadas, o direto pode continuar mais rápido no mesmo produto. Diferenças próximas de 1 variam entre execuções e não devem ser tratadas como limiar universal.

A execução real `49800515702` concluiu com sucesso a reconstrução da proveniência, download e verificação das equações canônicas e compilação do profiler atualizado. Está agora executando a amostra de joins reais; ainda não há artefato nem contagem real de dispatch ou comparação de tempos. O endpoint de logs retornou BlobNotFound numa consulta intermediária, mas o estado das etapas foi confirmado pela API de jobs.

### Auditoria pareada em slices reais — resultado concluído

Run `49800515702` concluiu com sucesso; artifact `16998923194`, arquivo `ah6_real_join_profile.json`. SHA-256 do JSON: `a4bad97b336f1a60c0a4ddf2513dfea78d828eef9e6c52b71c01a048410546a8` (confirmado contra o arquivo de checksum do artifact).

A amostra determinística selecionou 55 componentes e 604 joins:
- dispatcher shape-aware: 604 diretos, 0 gerais;
- slice product: 603/604 ≤256 e 1/604 >256; máximo 312, média 1,88245;
- kernel direto: 59.391 ns acumulados;
- kernel geral: 988.454 ns acumulados;
- dispatcher: 69.233 ns acumulados;
- cache incluindo construções: 2.524.507 ns; 257 hits, 951 construções, zero expulsões, pico 25.552 bytes.

O profiler verificou, para cada join amostrado, igualdade célula a célula entre direto, geral e dispatcher, além da classificação 30×2; qualquer divergência teria encerrado com erro. Na amostra, o geral consumiu aproximadamente 16,64 vezes o tempo do direto; o cache consumiu aproximadamente 42,5 vezes o tempo do direto. O dispatcher ficou cerca de 16,6% acima do tempo do kernel direto isolado, diferença pequena em termos absolutos (9,842 µs no total) e sujeita à granularidade/ruído do benchmark.

Interpretação limitada: evidência real favorável à seleção direta nos 604 joins amostrados, não estimativa probabilística para os 747.421.394 joins. A amostra foi construída por componentes escolhidos deterministicamente e fatias de caminhos espaçadas, sem sorteio uniforme. A decisão shape-aware é agora sustentada por equivalência exata e desempenho real nessa amostra, mas permanece experimental. Cache não deve ser usado como caminho principal. Nenhuma execução integral AH.6 foi iniciada.

### Ampliação da amostra por componentes — segunda rodada

Após a auditoria inicial de 604 joins, ampliei `profile_component_limit` de 64 para 256, preservando a seleção sistemática ao longo da ordenação por tamanho dos componentes e até 32 fatias de caminhos igualmente espaçadas por componente. O objetivo é aumentar a cobertura dos estratos de tamanho sem afirmar amostragem aleatória. O workflow ainda usa `--profile-real 32`; portanto, o teto teórico é 8.192 joins, sujeito a componentes/fatias sem joins admissíveis.

Commit `99268182f038caae54afa3478de3a12c0f7e957e`. Runs `49800913110` (perfil real) e `49800913142` (testes) foram disparados. A execução real ainda está em andamento; a regra shape-aware permanece experimental. A amostra anterior (55 componentes, 604 joins) e a nova rodada não devem ser combinadas como observações independentes, pois são determinísticas e potencialmente sobrepostas.

A CI de testes para a ampliação de amostra concluiu com sucesso no run `49800913142`. O perfil real ampliado `49800913110` permanece em execução na etapa de reconstrução da proveniência; ainda sem artifact. Nenhum novo censo global foi iniciado.

### Segunda auditoria real ampliada — 256 componentes

Run `49800913110` concluiu com sucesso; artifact `17001645011`. SHA-256 do JSON `ah6_real_join_profile.json`: `6851c19360e15aa084fd363f27a291a53f3fc909c1ac13751ad7743d4b5be648`. A CI de testes da alteração também passou no run `49800913142`.

Resultados da amostra determinística:
- 222 componentes efetivamente amostrados (limite 256; componentes sem fatias/join não entram);
- 2.390 joins verificados;
- dispatcher: 2.389 diretos e 1 geral;
- fatias A: mínimo 1, máximo 99, média 1,11046;
- fatias B: mínimo 1, máximo 99, média 1,20921;
- produto: 2.384/2.390 ≤256; 6 >256; máximo 1.980; média 3,25649;
- tempo acumulado direto: 160.863 ns;
- tempo acumulado geral: 2.393.226 ns;
- tempo dispatcher: 176.492 ns;
- cache incluindo construção: 7.000.731 ns; 1.023 hits, 3.757 construções, zero expulsões; pico 56.528 bytes.

O kernel geral consumiu aproximadamente 14,88 vezes o tempo do direto. O cache consumiu aproximadamente 43,5 vezes o tempo do direto. O dispatcher gastou 15.629 ns adicionais frente ao kernel direto isolado, cerca de 9,7% na soma medida; tempos absolutos muito pequenos, sensíveis ao ruído e à instrumentação.

A decisão encaminhou somente um join ao geral; logo, a regra shape-aware não força todos os slices para o caminho direto. As 2.390 comparações passaram pela verificação de igualdade entre kernel direto, geral e dispatcher. A amostra continua determinística, com componentes selecionados sistematicamente e slices espaçados; não representa amostragem probabilística dos 747.421.394 joins candidatos e não autoriza extrapolação da fração 2.389/2.390 para a população.

Conclusão metodológica: o resultado amplia a evidência empírica favorável ao despacho shape-aware em slices reais e reforça a decisão de não usar cache como caminho principal. A implementação permanece na branch experimental; nenhum censo integral AH.6 foi executado e nenhuma conclusão topológica decorre do benchmark.

### Instrumentação da exceção do dispatcher

A rodada ampliada mostrou um único join roteado ao kernel geral. Para que a decisão possa ser auditada sem inferência, acrescentei ao JSON do profiler os tamanhos exatos dos dois slices e seu produto para cada caso encaminhado ao geral (`general_dispatch_slice_a`, `general_dispatch_slice_b`, `general_dispatch_product`). A instrumentação não altera o predicado nem o kernel; apenas expõe a forma responsável pela exceção. Commit `188abd42b5bfd332d2d167d50be8c4b2949ddba5`. A nova execução CI será necessária para produzir o campo.

### Identificação exata da exceção — amostra ampliada

A execução instrumentada concluiu (run `49801291362`, artifact `16998969459`). O único join encaminhado ao kernel geral tinha slices `20 × 99`, produto `1.980`. Isso explica diretamente a decisão atual: produto maior que 1.024 e slice mínimo 20, abaixo de `DIRECT_MIN_SLICE=24`; portanto, não satisfaz nem a regra de produto pequeno nem a regra balanceada.

Os 2.390 joins da amostra foram mantidos: 2.389 diretos, 1 geral. Tempos acumulados desta execução: direto 243.216 ns; geral 3.652.455 ns; cache 9.448.016 ns. A razão geral/direto é aproximadamente 15,02; cache/direto aproximadamente 38,85. O tempo agregado de referência/dispatcher foi 261.552 ns. Como esses valores variam com ruído, carga e instrumentação, usar as razões apenas como evidência local, não como constante de desempenho.

A classificação de slice `20 × 99` foi exposta no JSON para orientar uma experiência específica, não para alterar automaticamente o limiar. Próxima verificação: acrescentar esse formato ao benchmark sintético pareado com quatro padrões de sobreposição e aos testes de despacho, para decidir se baixar o mínimo de 24 para 20 é justificável. Até lá, manter a regra sem alteração.

A forma observada `20 × 99` foi acrescentada aos quatro padrões do benchmark sintético (disjunto, linhas compartilhadas, colunas compartilhadas e coordenadas compartilhadas) e ao teste explícito de fronteira do predicado. A regra segue inalterada: `20 × 99` é encaminhado ao geral até que medições específicas mostrem vantagem consistente do direto em diferentes geometrias. Commits `bd3a9495c5d1659a729020739a5b3e9fb2eafd7f` (benchmark) e `b066c36effa30a284e5bb338adfc81b27b41b88f` (teste). CI pendente.

O benchmark sintético com o caso `20 × 99` concluiu no run `49801622393` (sucesso). Razão registrada como `general_over_direct`: abaixo de 1 favorece geral, acima de 1 favorece direto:
- disjunto: 0,772;
- linhas compartilhadas: 1,034 (vantagem direta pequena);
- colunas compartilhadas: 0,918;
- coordenadas compartilhadas: 1,448.

Portanto, os padrões disjunto e colunas compartilhadas favorecem o geral, enquanto coordenadas compartilhadas favorecem o direto. A decisão conservadora de manter `DIRECT_MIN_SLICE=24` é consistente com a heterogeneidade observada; não reduzir o limite para 20 com base num único slice real. Os tempos são benchmarks sintéticos, com 1.000 repetições, e variam conforme ambiente; diferenças pequenas (p.ex. 1,034) não são evidência robusta de superioridade.

O teste explícito `20 × 99` foi incluído. Duas primeiras execuções de CI falharam por escapes de newline introduzidos durante a edição do teste; o arquivo foi restaurado a partir da última versão válida e a alteração reaplicada preservando literais C++ e linhas. Run `49801949456` está validando a versão corrigida. Nenhuma mudança de limiar foi feita.

A versão corrigida do teste concluiu com sucesso no run `49801949456`: compilação diferencial, 501 casos, compilação do profiler AH.6, benchmark pareado com guarda diferencial e benchmark de despacho com a grade de quatro padrões. Assim, o caso 20×99 está coberto por teste explícito e a alteração de benchmark foi executada sem falha. O predicado permanece inalterado. Branch segue experimental.
