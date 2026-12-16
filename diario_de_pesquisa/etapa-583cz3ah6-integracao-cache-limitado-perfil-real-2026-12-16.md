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
