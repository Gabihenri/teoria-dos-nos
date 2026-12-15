# Auditoria independente do piloto Stage 486 — shard 0/64

Data: 2026-12-15  
Workflow: [49575343193](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49575343193)  
Job: 152651724556  
Commit executado: `4d720cb6e6f8679c2198e672103020691151af7f`  
Artefato: `stage486-n4-depth2-shard-0of64` (ID 16899576933)  
SHA-256 do ZIP: `fd464bf56c6c536bee451ee936be560e529ffdc0490a53a040ec2bee58e11ea0`

## 1. Resultado operacional

O workflow concluiu com sucesso. A busca de profundidade 2 processou as oito raízes atribuídas ao shard 0/64, respeitando o teto intermediário de comprimento 8. O log final registra 3.745 endpoints e zero melhorias estritas. O artefato foi carregado com sucesso.

## 2. Reprodução independente da enumeração e da BFS

Foi implementada uma reprodução independente em Python, sem importar os módulos de enumeração, ação de Artin ou vizinhança do Stage 486. A implementação usou redução livre em palavras de (F_4), composição explícita dos automorfismos de Artin e geração independente dos movimentos da apresentação.

| Métrica | Certificado | Reprodução independente |
|---|---:|---:|
| Palavras brutas na bola de comprimento 4 | 1.555 | 1.555 |
| Elementos distintos pela ação de Artin | 469 | 469 |
| Representantes no shard 0/64 | 8 | 8 |
| Novos estados na camada 1 (somados por raiz) | 179 | 179 |
| Novos estados na camada 2 (somados por raiz) | 3.566 | 3.566 |
| Endpoints não triviais somados por raiz | 3.745 | 3.745 |
| Transições dirigidas geradas | 6.540 | 6.540 |

Hash independente da lista ordenada de representantes do shard:

`53286ccebfba80859ba4b4b3a65e9fddd5e8d1627c10708394c1ff68438d53e1`

O hash coincide exatamente com `canonical_representatives_sha256` do certificado. Isso confirma a enumeração de raízes, a partição round-robin e a expansão BFS limitada do shard 0.

## 3. Leitura do certificado de perfil

Valores do artefato:
- `cyclic_profile_cache_entries`: 3.753 classes cíclicas em cache.
- `exact_profile_dp_evaluations`: 116.864 avaliações contabilizadas.
- `candidate_cyclic_cuts_profiled`: 116.684.
- `roots_with_strict_objective_improvement`: 0.
- Perfil canônico e perfil da vizinhança limitada: `[66, 7, 5, 14]).

A inspeção do código revela duas ressalvas de instrumentação:

1. `candidate_cyclic_cuts_profiled` não conta avaliações DP. O acumulador soma `word_length` para cada candidato. Como `profile_best` percorre todos os deslocamentos de 0 a `word_length - 1`, o valor 116.684 é exatamente o número de comparações de posições de corte, contando repetições por candidato, mas não o número de rotações distintas recalculadas. Recomenda-se renomeá-lo para `cyclic_cut_comparisons`.
2. A avaliação inicial `base_poly, _ = run_profile(args.strands, base)` ocorre antes da inicialização do contador `evaluations = 0`. Portanto, o total de chamadas a `run_profile` é 116.865, e não 116.864, se a métrica pretende incluir todas as chamadas. A correção futura deve inicializar o contador em 1 ou registrar explicitamente a avaliação de referência.

Não se deve interpretar a diferença entre 116.684 comparações de cortes e 116.864 avaliações DP como contradição: cada classe cíclica em cache pode ter várias rotações distintas, e cada rotação inédita é perfilada uma vez. O número de avaliações registrado também omite uma chamada inicial de referência; a contagem total de chamadas `run_profile` é 116.865.

## 4. O que foi e não foi auditado

**Reproduzido independentemente:**
- enumeração das 1.555 palavras;
- deduplicação em 469 elementos pela ação de Artin;
- seleção dos oito representantes do shard;
- hash exato dos representantes;
- contagens das duas camadas BFS;
- 3.745 endpoints e 6.540 transições dirigidas.

**Ainda não reproduzido independentemente nesta auditoria:**
- as 116.864 avaliações DP e seus perfis;
- a igualdade simbólica do polinômio do fecho em cada rotação;
- a ausência de melhorias após recalcular independentemente todos os perfis.

O script executado contém verificações/asserts de igualdade simbólica para cada rotação nova que entra no cache; o certificado registra os controles correspondentes. Isso é evidência interna do programa, não substitui uma segunda implementação independente da DP.

## 5. Interpretação e decisão

O resultado zero-melhoria está restrito às oito raízes do shard 0, à profundidade BFS 2, ao teto de comprimento intermediário 8 e aos movimentos implementados da apresentação padrão de Artin. Não fecha a classe de equivalência completa, não inclui conjugação geral ou movimentos de Markov e não demonstra otimalidade global.

**Decisão:** aceitar a reprodução independente da enumeração/BFS; manter o resultado de perfil como validado pelo próprio programa, mas ainda sem reprodução algébrica independente; corrigir a instrumentação em uma revisão futura sem alterar o certificado original; não iniciar os outros 63 shards até avaliar custo e estratégia de auditoria. A branch `main` permanece intocada.


## 6. Auditoria independente adicional da DP de Laurent

Foi escrita uma segunda implementação independente da DP de fronteira, usando:
- união-busca própria para as componentes de conectividade;
- canonização independente das partições;
- dicionários esparsos de expoente inteiro para coeficientes inteiros;
- convolução exata com \(\delta=-A^2-A^{-2}\);
- fechamento independente dos terminais superior e inferior.

A implementação não importou nem chamou `transition`, `run_profile`, `sparse_frontier_dp` ou os módulos do repositório.

Resultados reproduzidos:

1. **80 palavras aleatórias de quatro fios**, com comprimentos entre 0 e 9: a DP independente coincidiu termo a termo com uma soma de estados exaustiva independente em todos os 80 casos.
2. **16 cortes cíclicos** da palavra-base de 16 cruzamentos: os 16 polinômios coincidiram exatamente.
3. **25 conjugados aleatórios** da palavra-base, com conjugadores de comprimento até 4: os 25 polinômios coincidiram exatamente com o polinômio-base.
4. O perfil da palavra-base sem rotação foi reproduzido como `[93, 10, 6, 14]`.
5. O melhor corte cíclico independente foi o deslocamento 11, com perfil `[66, 7, 5, 14]`, exatamente o perfil canônico registrado no certificado Stage486.

Os quatro componentes do perfil são, nesta ordem: máximo de termos de suporte total em uma camada, máximo de suporte por estado, máximo de bits dos coeficientes e máximo de estados vivos.

### Limite desta auditoria algébrica

Esta reprodução valida independentemente a implementação matemática da DP em testes aleatórios curtos e para todos os cortes da palavra-base, e confirma a invariância do polinômio nos conjugados amostrados. **Ela ainda não recalculou as 116.864 avaliações DP do piloto, nem verificou independentemente a ausência de melhorias em todos os 3.745 endpoints.** Portanto, o resultado global zero-melhoria do shard continua sendo certificado pelo programa original, não por uma segunda execução integral independente.

## 7. Decisão atualizada

A confiança na rotina algébrica foi elevada por uma implementação independente e por comparações exatas com soma de estados exaustiva em 80 casos. O perfil canônico da palavra-base também foi reproduzido exatamente.

Ainda não há auditoria independente integral da vizinhança Stage486. Antes de expandir os outros 63 shards, a próxima tarefa é reproduzir todos os endpoints e calcular, com a DP independente, todos os perfis candidatos ou ao menos executar uma validação integral por raiz com rastreabilidade de cache. A correção dos contadores deve ocorrer em uma nova versão do script, preservando o artefato original.


## 8. Auditoria integral independente da DP — conclusão

**Esta seção substitui a limitação provisória da seção 7.** Foi concluída uma segunda execução integral da vizinhança, com implementação independente da ação de Artin, da BFS, da DP de fronteira e da aritmética Laurent esparsa.

### Método independente

- Ação de Artin em (F_4) implementada diretamente por substituição e redução livre de palavras.
- Vizinhança BFS reconstruída a partir dos reladores da apresentação, com verificação da igualdade de cada candidato pela ação de Artin.
- DP própria com união-busca, partições canônicas e polinômios esparsos `dict[int,int]`; não importa nem chama os módulos do projeto.
- Para cada conjugador, foram calculadas todas as rotações cíclicas distintas. Cada polinômio foi comparado exatamente, coeficiente a coeficiente, com o polinômio-base.
- O objetivo foi recalculado a partir das camadas da DP independente, respeitando a ordem lexicográfica do certificado.

### Resultado integral

| Verificação | Reprodução independente |
|---|---:|
| Raízes do shard | 8 |
| Endpoints | 3.745 |
| Transições dirigidas | 6.540 |
| Classes cíclicas/conjugadores perfilados | 3.753 |
| Rotações distintas avaliadas pela DP | 116.864 |
| Polinômios de fecho iguais ao polinômio-base | 116.864/116.864 |
| Raízes com melhoria estrita | 0/8 |
| Endpoints com melhoria estrita | 0/3.745 |

A soma das posições de corte dos endpoints é 116.684; os oito perfis-base das raízes acrescentam 180 posições. A soma total é 116.864. Todas as 3.753 classes cíclicas desta execução têm o número completo de rotações distintas igual ao comprimento da palavra.

A implementação também reproduziu o perfil-base sem rotação `[93, 10, 6, 14]` e o melhor perfil `[66, 7, 5, 14]`, no deslocamento 11 para o melhor global. Para cada uma das oito raízes, o perfil canônico e o melhor perfil na vizinhança limitada foram ambos `[66, 7, 5, 14]`.

### Resultado por raiz

| Raiz no shard | Endpoints | Perfil canônico | Melhor na vizinhança | Melhoria |
|---:|---:|---:|---:|---:|
| 0 | 72 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |
| 1 | 408 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |
| 2 | 406 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |
| 3 | 595 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |
| 4 | 566 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |
| 5 | 566 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |
| 6 | 566 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |
| 7 | 566 | [66, 7, 5, 14] | [66, 7, 5, 14] | Não |

### Reconciliação da instrumentação

O contador `exact_profile_dp_evaluations=116864` do certificado conta as avaliações das rotações novas no cache. Ele não inclui a chamada inicial que calcula o polinômio-base antes de zerar/inicializar o contador. Assim, há 116.864 avaliações de rotações mais uma avaliação de referência: 116.865 chamadas totais à rotina de perfil. A reprodução independente confirma os 116.864 perfis distintos do cache e a avaliação separada do polinômio-base.

O campo `candidate_cyclic_cuts_profiled=116684` representa a soma dos comprimentos conjugados dos 3.745 endpoints — posições de corte comparadas, com repetições entre candidatos — e não o número de chamadas DP. Deve ser renomeado em futura versão para `candidate_cyclic_cut_comparisons`.

### Conclusão e escopo

O resultado zero-melhoria do Stage486 shard 0 está agora **reproduzido integralmente por uma segunda implementação independente**, inclusive a preservação exata do polinômio do fecho em todas as 116.864 rotações avaliadas. Isso fecha a auditoria computacional deste shard, não a equivalência completa de palavras nem a otimalidade global.

A conclusão permanece limitada a quatro fios, oito raízes selecionadas entre os 469 representantes da bola shortlex de comprimento 4, profundidade BFS 2, teto intermediário 8 e movimentos da apresentação padrão de Artin. Não inclui conjugação geral nem movimentos de Markov.

**Decisão:** aceitar Stage486 shard 0 como reproduzido independentemente. Antes de lançar os outros 63 shards, corrigir os nomes/contadores numa nova revisão e executar um piloto de custo instrumentado com tempo e memória de pico. Não alterar o artefato original nem a branch `main`.


## 9. Revisão do verificador executável e CI

Na revisão do script autônomo versionado, foi identificado um detalhe semântico: a primeira versão usava comprimento da palavra e deslocamento cíclico como componentes de desempate dentro da comparação que detectava melhoria. Isso poderia confundir uma troca de representante com melhoria do objetivo matemático.

Correção aplicada no commit `ffb876a94639a9607523b614338d026989d24473`: melhoria estrita agora compara exclusivamente o vetor de quatro componentes do perfil. Comprimento, conjugador e deslocamento são usados somente para desempate determinístico quando os perfis coincidem.

Uma execução inicial da CI, run [49581502779](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49581502779), iniciou antes dessa correção e concluiu com sucesso, mas usou o comparador antigo e não é tomada como aprovação da versão corrigida. A execução corrigida, run [49582020030](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49582020030), executou o commit `ffb876a94639a9607523b614338d026989d24473` e concluiu com **success**. O job `152676639386` terminou todas as etapas, incluindo upload do artefato `stage487-independent-stage486-shard0` (ID `16902335304`).

O certificado automatizado confirmou: 1.555 palavras brutas, 469 elementos distintos, 8 raízes, 179 estados novos na camada 1, 3.566 na camada 2, 3.745 endpoints, 6.540 arestas, 3.753 classes cíclicas, 116.864 rotações avaliadas e 116.864 igualdades exatas de polinômios. O comparador corrigido registrou zero melhorias estritas. O tempo da auditoria foi 147,282 segundos. O SHA-256 do ZIP do artefato corrigido é `057a4f556f8fe1381289dc75ffbd0e4c3909ba8a2259a757211813c4ee319b99`.

A conclusão matemática das seções anteriores agora tem também reprodução automatizada versionada com o comparador corrigido. O escopo permanece finito e limitado ao shard 0/64; não implica fechamento completo de equivalência nem otimalidade global.


## 10. Liberação do piloto seguinte

Com a execução corrigida do Stage487 aprovada e o artefato independente inspecionado, o shard 0/64 está fechado como auditoria computacional. A liberação não autoriza a execução em lote dos 63 shards restantes. O próximo passo controlado é somente o shard 1/64, mantendo quatro fios, profundidade 2 e teto intermediário 8. A nova execução registrará também tempo e memória de pico para estimar custo antes de qualquer expansão adicional.

A branch `main` permanece intocada. A auditoria do shard 1 será independente e terá seu próprio certificado; não será extrapolada a partir dos resultados do shard 0.


## 11. Auditoria independente do shard 1/64 — Stage488

A auditoria independente do shard 1/64 foi concluída com sucesso no workflow [#49583713227](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49583713227), no commit `4397909888fec234b7c9063ddb6e9f8b49159582`.

Parâmetros: quatro fios, raízes obtidas da bola de palavras de comprimento até 4, BFS de profundidade 2, teto de comprimento intermediário 8. A implementação de auditoria é autônoma: ação de Artin em F4, geração independente da vizinhança BFS e DP de fronteira com aritmética Laurent inteira esparsa.

Resultados reproduzidos:

- 1.555 palavras brutas e 469 elementos de trança distintos;
- 8 raízes no shard 1/64;
- 185 estados novos na camada 1 e 3.667 na camada 2, totalizando 3.852 endpoints;
- 6.722 arestas dirigidas;
- 3.860 classes cíclicas e 119.752 rotações avaliadas;
- 119.752 comparações com polinômios exatos iguais;
- zero raízes com melhoria estrita;
- perfil de referência sem rotação: (93, 10, 6, 14);
- melhor perfil canônico e limitado: (66, 7, 5, 14).

A distribuição de endpoints por raiz foi [159, 430, 408, 591, 568, 564, 566, 566]. O hash SHA-256 dos representantes ordenados é `f0db3c65dd387b7431798d48a57ad6c437688c29af2e01dadd72105d67451dae`.

A auditoria levou 123,538 segundos e atingiu pico de memória residente de 72.796 KiB. O artefato independente `stage488-independent-shard1-audit` (ID 16901622300) tem SHA-256 `019d4f69d79c28ec382fb9e57529a8592735c9b78d89565a15c170d8c1d3aef8`.

**Limite de homologação:** esta auditoria independente foi aprovada, mas a execução primária Stage488 ainda não disponibilizou o certificado de produção do shard 1. Portanto, os resultados acima ainda não foram confrontados com o certificado primário; o shard 1 não está fechado administrativamente. Não autoriza expansão em lote. Não há prova de equivalência completa de palavras de trança nem de otimalidade global.

A branch `main` permanece intocada.


## 12. Correção semântica do contador de melhoria estrita

Na revisão do código do piloto primário Stage488, foi identificado que o campo `roots_with_strict_objective_improvement` usava a chave completa de ordenação dos candidatos. Essa chave inclui, após os quatro componentes do perfil, desempates por comprimento da palavra, comprimento e ordem do conjugador e deslocamento cíclico. Assim, uma troca apenas de desempate poderia ser contada indevidamente como melhoria estrita.

O código foi corrigido no commit `ff1c20523da9c4fdcb4e00d28e48ea0612b566d4`: o contador agora incrementa somente quando `tuple(local_best["objective"]) < tuple(baseline["objective"])`. A ordenação completa continua disponível para selecionar representantes determinísticos quando os perfis são iguais.

**Importante:** a execução primária #49583019066 foi iniciada antes dessa correção e continua associada ao commit antigo `14dde2374e76fea4a83cca33ea9deca22d9e50e3`. Seus resultados não serão apresentados como se tivessem sido produzidos pelo comparador corrigido. A alteração aplica-se às próximas execuções. A auditoria independente #49583713227 já comparou apenas o perfil objetivo e permanece válida.

Na última consulta, a execução primária ainda estava `in_progress`, sem artefato publicado e sem atualização do registro do job desde `2026-12-15T15:58:43Z`; a leitura dos logs retornou BlobNotFound. A execução duplicada #49583096362 continuava pendente na fila de concorrência. Não foi iniciado outro processamento nem realizado cancelamento.

A branch `main` continua no commit `e2aa89dafa53bcb55e5d94ffefb1287ce5b5b1ea`.


## 13. Esclarecimento sobre o disparo automático do shard 0

A execução #49585695186 não foi um disparo sem filtro: a inspeção do workflow `.github/workflows/borromean-stage486-depth-two-pilot.yml` confirmou que seu filtro `paths` inclui explicitamente `scripts/borromean_stage486_artin_presentation_four_strands_depth_two.py`. Portanto, o commit corretivo do script acionou de forma prevista uma nova execução do shard 0. O workflow Stage488 do shard 1, por sua vez, filtra apenas alterações no próprio arquivo YAML e não foi reexecutado por esse commit.

A execução #49585695186 está sendo usada como teste da correção no shard 0; ela não substitui nem cancela a execução primária do shard 1. Ambas permanecem isoladas por grupos de concorrência distintos. Na consulta mais recente, a execução #49585695186 ainda estava em andamento, sem artefato. A execução #49583019066 do shard 1 também permanecia em andamento, sem atualização de estado desde 15:58:43 UTC, e a duplicata #49583096362 permanecia pendente.

Assim, o disparo do shard 0 é comportamento previsto pela configuração existente, não evidência de defeito no filtro. Não foi alterada a configuração dos workflows.


## 14. Nova checagem operacional — 16:13 UTC

Consulta às execuções e aos jobs confirmou que não houve mudança de estado desde a rodada anterior:

- Stage488 shard 1 primário, run `49583019066`, job `152679357302`: `in_progress`, sem atualização do run desde `15:58:43Z`, etapa de cálculo ainda marcada em execução, nenhum artefato.
- Duplicata do shard 1, run `49583096362`: `pending`, sem job reportado.
- Stage486 shard 0 com comparador corrigido, run `49585695186`, job `152688915288`: `in_progress`, cálculo em andamento, nenhum artefato e sem atualização desde `16:10:38Z`.
- Tentativas de leitura dos logs dos dois jobs retornaram HTTP 404 `BlobNotFound`; isso impede observar progresso interno, mas não prova que os processos tenham falhado ou terminado.
- Auditoria independente Stage488 shard 1, run `49583713227`: continua `completed/success`.

A API de leitura disponível não oferece ação de cancelamento de execução. Não foi feito cancelamento nem novo disparo. A duplicata permanece bloqueada pela política de concorrência `cancel-in-progress: false`.

**Decisão:** manter o congelamento de novos shards. Os dados independentes de shard 0 e shard 1 já mostram o mesmo melhor perfil limitado `(66, 7, 5, 14)` e zero melhoria estrita nas 16 raízes auditadas; isso representa apenas 16 das 469 raízes (aproximadamente 3,41%), não permite extrapolação para as demais nem prova ótimo global. A próxima ação científica é obter e comparar os certificados primários, e a próxima ação operacional é resolver a falta de logs/execuções sem estado atualizado antes de submeter mais carga.

A branch `main` permanece em `e2aa89dafa53bcb55e5d94ffefb1287ce5b5b1ea`.


## 15. Diagnóstico comparativo do custo de execução — 16:20 UTC

Foi feita inspeção estática, lado a lado, do núcleo de perfil do piloto primário e do verificador independente Stage488.

### Diferença concreta encontrada

O piloto primário chama `profile_best` em `scripts/borromean_stage480_one_step_braid_rewrites.py`. Para cada rotação cíclica inédita, ele:

1. calcula o perfil por `run_profile`;
2. converte o polinômio esparso inteiro para uma expressão SymPy;
3. executa `sp.expand(sparse_to_sympy(polynomial) - sparse_to_sympy(base_polynomial))`;
4. compara o resultado simbólico com zero.

O verificador independente Stage488, por sua vez, implementa sua própria DP com dicionários esparsos `dict[int, int]` e compara diretamente `polynomial == base_polynomial`. Essa igualdade é exata no anel de Laurent com coeficientes inteiros, desde que os dicionários estejam normalizados sem coeficientes zero — condição mantida pelas rotinas `add`/acumulação e filtragem de estados.

Portanto, há uma explicação técnica plausível e localizada para a diferença de tempo: o piloto primário realiza conversão e expansão simbólica SymPy em cada uma das mais de cem mil rotações, enquanto o verificador compara representações esparsas canônicas diretamente. **Isso identifica um provável gargalo no código, mas não prova que seja a única causa da demora observada**, pois os logs de execução ainda não estão acessíveis.

### Correção proposta, ainda não aplicada

Substituir a verificação simbólica repetida por igualdade exata dos dicionários esparsos normalizados, preservando a DP original e a condição matemática:

`assert polynomial == base_polynomial`

Antes de substituir no pipeline oficial, a mudança deve passar por teste diferencial: comparar o resultado antigo (SymPy expandido) e o novo (dicionário exato) em uma bateria determinística de palavras, incluindo as palavras-base, todas as rotações do testemunho e amostras com sinais mistos. A comparação deve ser bit a bit no mapa expoente-coeficiente.

### Decisão operacional

Não alterei o script enquanto as duas execuções primárias estão ativas; isso evita introduzir uma terceira variante no meio da medição e disparar execuções concorrentes. Não iniciei novos shards.

A próxima revisão deve aplicar a otimização em commit isolado, com teste diferencial e medição de tempo/memória, depois que as execuções atuais terminarem ou forem formalmente encerradas. A conclusão matemática continua limitada aos shards auditados.


## 16. Justificativa algébrica da comparação esparsa direta

A substituição proposta não é uma heurística numérica. Ela decorre da unicidade da representação de um polinômio de Laurent.

Seja P(A) = sum_k c_k A^k, com suporte finito e coeficientes inteiros. O anel Z[A,A^{-1}] é, como módulo sobre Z, livre com base formada pelas potências A^k, para k inteiro. Portanto:

P = Q se, e somente se, o coeficiente de A^k em P coincide com o coeficiente de A^k em Q para todo k inteiro.

Na representação esparsa normalizada, isso equivale exatamente a comparar os mapas `dict[int, int]` por igualdade.

### Hipóteses computacionais verificadas no código

- As chaves são expoentes inteiros.
- Os valores são coeficientes inteiros exatos, não números de ponto flutuante.
- `add` elimina entradas cujo coeficiente se torna zero.
- `mul` elimina coeficientes finais nulos.
- `scale_shift` preserva apenas coeficientes não nulos.
- `run_profile` agrega usando essas operações e descarta estados com polinômio vazio.

Assim, os polinômios devolvidos por `run_profile` estão em forma esparsa normalizada. A igualdade de dicionários é, portanto, equivalente à igualdade após expansão simbólica. Não se perde informação algébrica.

### Escopo da otimização

A troca reduz apenas o custo da **verificação de preservação do fecho**. Ela não altera:
- as transições da DP;
- a ordem de suavizações;
- a contagem de componentes fechadas;
- os coeficientes ou expoentes produzidos;
- o perfil objetivo.

Ainda falta medir o ganho de execução em ambiente CI e executar a bateria diferencial antes de modificar o caminho primário. A prova algébrica justifica a equivalência da operação; não substitui o teste de implementação nem demonstra por si só que o gargalo observado explica todo o atraso.

### Estado operacional rechecado

Na última consulta:
- Stage488 shard1 primário (#49583019066): ainda `in_progress`, etapa de cálculo ativa, sem artefato; `updated_at` permanecia em 15:58:43Z.
- Reexecução duplicada (#49583096362): `pending`, sem job iniciado.
- Stage486 shard0 corrigido (#49585695186): ainda `in_progress`, etapa de cálculo ativa, sem artefato; `updated_at` permanecia em 16:10:38Z.

Esses metadados não demonstram que os processos estejam travados nem que tenham falhado. Não foi iniciado outro shard nem alterado o código do cálculo em execução. A branch `main` continua fora do escopo.


## 17. Interpretação matemática do perfil: invariante topológico versus largura da representação

A análise das rotinas `profile_best`, `run_profile` e da construção `conjugator + base + inverse(conjugator)` permite separar duas grandezas que não devem ser confundidas.

### 17.1 O que é preservado topologicamente

Se β é a trança-base e c é uma trança conjugadora, então cβc^{-1} é conjugada a β em B_4. Pelo movimento de conjugação de Markov, seus fechos orientados são isotópicos. Além disso, uma decomposição de palavra uv e sua rotação cíclica vu representam fechos isotópicos. Por fim, as relações da apresentação de Artin substituem palavras sem alterar o elemento de B_4.

Consequentemente, a igualdade exata do colchete de Kauffman calculado para esses representantes é a verificação esperada de um invariante do fecho. Ela é um controle de correção do cálculo, não uma descoberta de que os representantes têm o mesmo tipo de nó: essa equivalência já decorre das operações permitidas.

### 17.2 O que o perfil mede

O vetor W(w) = (T(w), S(w), B(w), L(w)) é definido a partir das camadas intermediárias da DP associada à palavra específica w:
- T(w): maior soma dos suportes polinomiais de todos os estados vivos em uma camada;
- S(w): maior suporte de um único estado;
- B(w): maior comprimento em bits de um coeficiente intermediário;
- L(w): maior número de estados vivos.

Essas quantidades dependem da ordem dos geradores e da posição do corte na palavra. Elas não são invariantes do fecho. São medidas de largura/custo da **representação escolhida para executar uma DP exata**.

Há uma evidência numérica direta dessa dependência: a palavra-base sem rotação tem perfil (93, 10, 6, 14), enquanto o melhor corte cíclico encontrado tem (66, 7, 5, 14), embora ambos produzam exatamente o mesmo polinômio final. A rotação não mudou o objeto topológico; mudou a sequência de estados intermediários.

### 17.3 Formulação correta do problema computacional

O experimento pode ser formalizado como a minimização de uma largura de representação sobre uma família restrita de palavras que apresentam o mesmo fecho:
`min_{w em R(beta)} W(w)`,
onde R(beta) é a família efetivamente gerada pelas conjugações amostradas, relações de Artin na BFS limitada e cortes cíclicos. A ordem lexicográfica dos quatro componentes é a convenção de otimização do experimento.

Essa formulação evita duas interpretações incorretas:
1. (66,7,5,14) não é um invariante de nó ou de trança;
2. a ausência de melhoria nos shards auditados não prova que esse seja o mínimo sobre todas as palavras cujo fecho é isotópico ao fecho de beta.

O resultado atual é um **limite superior construtivo** para a largura mínima nessa classe muito mais ampla, pois existe ao menos um representante com esse perfil. Não temos, até agora, um limite inferior correspondente que force qualquer representante a ter perfil lexicograficamente maior ou igual a (66,7,5,14).

### 17.4 Próxima pergunta matemática

A próxima linha de investigação não deve procurar uma explicação topológica para o número 66 como se fosse um invariante. Deve procurar:
- limites inferiores para T(w), S(w), B(w) ou L(w) impostos pelo polinômio final e pela estrutura da DP;
- uma caracterização de quando uma rotação reduz os picos intermediários;
- relações entre a largura observada e parâmetros combinatórios do diagrama de trança (por exemplo, largura de fronteira do grafo de conectividade associado à sequência de cruzamentos).

Uma primeira hipótese de trabalho — ainda não teorema — é que L(w) e parte de T(w) estejam relacionados à largura de separadores de conectividade induzidos pelos prefixos da palavra. Para testá-la, será necessário extrair, camada a camada, as partições de terminais e comparar sua estrutura com decomposições de caminho do grafo associado ao diagrama. Não se deve afirmar equivalência com pathwidth antes dessa construção formal.

### 17.5 Estado operacional

Na consulta mais recente, os dois cálculos primários continuavam marcados como `in_progress`, sem artefatos, e a execução duplicada do shard 1 continuava `pending`. Os horários de atualização dos registros permaneciam em 15:58:43Z e 16:10:38Z, respectivamente. Isso não prova travamento. A decisão de não iniciar novos shards permanece válida.


## 18. Limite combinatório exato para o número de estados vivos

A inspeção de `transition` no Stage464 permite obter um limite estrutural mais forte do que o limite genérico pelo número de Bell.

### Proposição

Para a DP de colchete implementada, com n fios e suavizações planares de um diagrama de trança, todo estado alcançável é uma conexão planar não cruzada dos 2n terminais da fronteira (n terminais superiores e n terminais da fronteira corrente). Em particular, cada bloco da partição canônica contém exatamente dois terminais. Logo, o número de estados alcançáveis em qualquer camada é no máximo o número de emparelhamentos não cruzados de 2n pontos:
`C_n = (1/(n+1)) binomial(2n,n)`.

### Justificativa

No diagrama parcial formado pelos primeiros cruzamentos já processados, cada vértice interno de uma suavização tem grau 2 e cada terminal da fronteira tem grau 1. Portanto, cada componente que ainda toca a fronteira é um caminho com exatamente dois terminais de fronteira; componentes sem terminais são círculos já fechados e são contabilizados separadamente pelo algoritmo. Como todas as conexões são realizadas dentro de uma faixa planar, dois caminhos de fronteira não podem se cruzar. A partição projetada sobre os terminais superiores e a fronteira corrente é, assim, um emparelhamento não cruzado.

O número desses emparelhamentos satisfaz a recorrência de Catalan: escolhendo o parceiro do primeiro ponto, os pontos internos e externos formam dois problemas independentes menores. Com C_0=1, obtém-se C_n = soma_{k=0}^{n-1} C_k C_{n-1-k} = binomial(2n,n)/(n+1).

### Consequência para quatro fios

Para n=4:
`C_4 = binomial(8,4)/5 = 14`.

O valor observado `peak_live_states=14` atinge, portanto, o teto combinatório exato da representação de fronteira. Isso significa que pelo menos uma camada da palavra testemunho visita todos os 14 emparelhamentos não cruzados possíveis.

Esse fato é estruturalmente mais informativo do que dizer apenas que a busca observou 14 estados: a DP atingiu o espaço inteiro de estados que a planaridade permite para quatro fios.

### Limites da conclusão

1. O resultado é um **limite superior** para L(w), não um limite inferior para o perfil ótimo. Outra palavra equivalente pode evitar alguns estados e ter L(w)<14.
2. A conclusão depende da planaridade e do fato de cada suavização produzir conexões do tipo caminho/círculo. Não se aplica automaticamente a uma DP genérica sobre partições ou a diagramas não planares.
3. O limite não restringe diretamente T(w), S(w) ou B(w), pois esses componentes dependem dos polinômios associados aos estados e de suas somas/cancelamentos.

### Consequência experimental imediata

A dimensão L do perfil deve ser interpretada como **ocupação do espaço de estados planar**, com teto conhecido C_n. Para quatro fios, a palavra atual satura essa dimensão. Em estudos futuros, convém registrar não apenas o máximo de estados vivos, mas também quais emparelhamentos aparecem em cada camada e a primeira camada em que todos os 14 coexistem. Isso permitirá investigar se a saturação é inevitável para a classe de fecho considerada ou apenas característica dos representantes amostrados.

A proposição é uma consequência combinatória da geometria da DP; ainda não estabelece um limite inferior para a largura total nem para os outros três componentes do perfil.


## 19. Saturação Catalan verificada no testemunho de 16 cruzamentos e em todos os seus cortes cíclicos

Foi feita uma propagação independente de conjuntos de estados, usando a regra de conectividade de `transition` do Stage464, mas sem pesos de Laurent. A palavra de quatro fios foi lida diretamente do testemunho `best_word` do certificado Stage470 (16 letras). Em cada cruzamento, propagaram-se as duas suavizações I/E e deduplicaram-se as partições canônicas.

### Contagens por camada para a palavra original

Camada (número de cruzamentos processados):
`0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16`

Estados distintos:
`1,2,4,8,10,13,13,13,14,14,14,14,14,14,14,14,14`

A primeira saturação ocorre na camada 8. Foram verificados em todas as camadas:
- cada bloco tem exatamente dois terminais;
- nenhum par de conexões se entrelaça na ordem cíclica da fronteira;
- o conjunto final contém exatamente 14 emparelhamentos distintos.

### Teste de todos os 16 cortes cíclicos

A mesma propagação foi repetida para cada uma das 16 rotações da palavra. Todas as 16 rotações atingem os 14 estados. A primeira camada de saturação depende do corte:

| Corte cíclico | Primeira camada com 14 estados |
|---:|---:|
| 0 | 8 |
| 1 | 12 |
| 2 | 11 |
| 3 | 10 |
| 4 | 11 |
| 5 | 10 |
| 6 | 9 |
| 7 | 9 |
| 8 | 8 |
| 9 | 7 |
| 10 | 9 |
| 11 | 9 |
| 12 | 8 |
| 13 | 8 |
| 14 | 7 |
| 15 | 9 |

Isso é compatível com a interpretação do perfil: a rotação altera a ordem temporal em que os estados são visitados, mas, neste testemunho, não reduz o máximo de estados vivos. O pico L=14 é, portanto, invariável dentro dos 16 cortes cíclicos desta palavra, embora não haja prova de invariância sob todas as palavras equivalentes.

### Conclusão estritamente autorizada

Para este testemunho de 16 cruzamentos e para todos os seus cortes cíclicos, a DP visita todos os 14 emparelhamentos planares possíveis. Assim, o quarto componente do perfil não pode ser melhorado apenas por uma rotação cíclica dessa palavra.

Isto **não** prova que L=14 seja inevitável para qualquer conjugado, qualquer palavra equivalente na apresentação de Artin ou qualquer apresentação Markov-equivalente do fecho. Para investigar isso, será necessário ampliar a classe de representantes, mantendo a verificação de equivalência.

O teste de conjuntos de estados é combinatório e independente dos coeficientes de Laurent; ele confirma a ocupação dos estados, mas não substitui a auditoria algébrica do polinômio.


## 20. Fechamento do cálculo primário do shard 1 (Stage488)

A execução primária do shard 1 terminou com sucesso e publicou o artefato. Isso permite comparar agora o cálculo principal com a auditoria independente já registrada na Seção 17.

- Workflow: `49583019066`
- Job: `152679357302`
- Commit executado: `14dde2374e76fea4a83cca33ea9deca22d9e50e3`
- Artefato: `stage488-n4-depth2-shard-1of64`, ID `16904395583`
- SHA-256 do ZIP: `d12c30f0e18b68d848ceceb8a19b77bad3789c1a4f9e3035b3be813fa17b13fe`
- Tempo de parede: 23 min 44,23 s
- Tempo de CPU: 1423,92 s
- Pico de RSS: 111960 KiB
- Exit status: 0

O certificado primário reporta: 8 raízes, 185 endpoints na camada 1, 3667 na camada 2, 3852 endpoints somados, 6722 arestas dirigidas, 3860 classes cíclicas em cache, 119752 avaliações exatas de DP e zero melhorias no perfil registrado.

A auditoria independente do mesmo shard já havia reproduzido os mesmos números combinatórios e o mesmo perfil:
- base: (93,10,6,14);
- melhor canônico e melhor na vizinhança limitada: (66,7,5,14);
- zero melhoria estrita do objetivo de quatro componentes;
- hash dos representantes: `f0db3c65dd387b7431798d48a57ad6c437688c29af2e01dadd72105d67451dae`.

**Ressalva de versão:** o cálculo primário foi executado no commit `14dde237...`, anterior à correção do comparador de melhoria estrita. Portanto, o campo `roots_with_strict_objective_improvement` do artefato primário não deve ser usado sozinho como prova de comparação correta. A auditoria independente aplicou explicitamente a comparação apenas aos quatro componentes e confirmou zero melhorias. Os dados de enumeração, contagens, perfil e recurso são reproduzidos entre os dois fluxos.

A execução duplicada `49583096362` passou a executar após a liberação da concorrência; ela não é necessária para validar o shard, que já tem cálculo primário e auditoria independente bem-sucedidos. Não iniciar novos shards até reconciliar os processos ainda ativos.


## 21. Busca combinatória curta por conjugação: nenhum corte evita os 14 estados

Para testar se a saturação anterior era apenas consequência da palavra escolhida, foi feita uma busca independente sobre conjugados da testemunha Stage470 de 16 letras.

Foram enumerados todos os conjugadores reduzidos de comprimento até 2 nos três geradores da trança de quatro fios:
- comprimento 0: 1 conjugador;
- comprimento 1: 6 conjugadores;
- comprimento 2: 30 conjugadores sem cancelamento livre imediato;
- total: 37 conjugadores.

Para cada conjugador (g), foi formada a palavra (geta g^{-1}). Em seguida, cada corte cíclico dessa palavra foi avaliado por propagação de estados de emparelhamento, usando as duas suavizações por cruzamento e deduplicação de partições canônicas. Foram examinados 724 cortes no total:
[
16+6cdot18+30cdot20=724.
]

**Resultado:** todos os 724 cortes atingiram 14 estados vivos em algum ponto. Portanto, nenhum dos 37 conjugadores testados reduz o pico de estados abaixo de 14, mesmo permitindo escolher livremente o corte cíclico depois da conjugação.

Este teste usa apenas o componente combinatório (L), não recalcula (T,S,B), e não demonstra que a saturação seja inevitável. A busca cobre conjugadores de comprimento no máximo 2, não todos os conjugadores nem todas as palavras equivalentes por relações de Artin. Também não inclui estabilizações/destabilizações de Markov.

### Consequência de pesquisa

A tentativa mais imediata de reduzir (L) — conjugação muito curta seguida de corte cíclico otimizado — não funciona para esta testemunha. O próximo experimento útil deve explorar reescritas internas por comutação distante e Yang–Baxter, ou conjugadores mais longos, mas com poda e certificação de equivalência para evitar explosão combinatória.


## 22. Stage489 — busca local de reescritas internas, profundidade 2

Foi ampliada a busca de estados para além das rotações e conjugadores curtos. A partir da palavra testemunha de quatro fios com 16 letras, foi executada BFS pelas relações da apresentação de Artin em contextos arbitrários:
- cancelamento livre de pares inversos adjacentes;
- inserção livre de pares inversos em qualquer lacuna, quando respeitado o teto de comprimento 18;
- comutação de geradores distantes, com sinais arbitrários;
- relação de Yang–Baxter positiva e sua inversa.

A busca foi limitada a profundidade 2. Resultado:
- 90 palavras novas na camada 1;
- 363 palavras novas na camada 2;
- 454 palavras distintas incluindo a raiz;
- 896 arestas dirigidas geradas;
- histograma de comprimentos: 4 palavras de comprimento 14, 82 de comprimento 16 e 368 de comprimento 18.

Para cada uma das 454 palavras, foram avaliados todos os cortes cíclicos. Total: 7992 cortes. A propagação independente dos conjuntos de estados encontrou pico 14 em **todos os cortes de todas as palavras**. Não houve sequer um corte com pico 13.

A equivalência foi verificada calculando a ação de Artin em (F_4): todas as 454 palavras produziram exatamente a mesma automorfia que a palavra-base. Assim, o resultado não depende apenas da confiança informal nas regras de reescrita.

### Conclusão autorizada

Na vizinhança de apresentação de profundidade 2, com teto intermediário de 18 letras, centrada nesta testemunha de 16 letras, a minimização sobre cortes cíclicos não reduz (L): o máximo de estados vivos permanece 14 em todos os 7992 cortes avaliados.

Esse resultado é mais forte que o teste isolado de conjugadores curtos, mas permanece finito. Não cobre profundidade maior, teto de comprimento maior, todos os conjugados ou movimentos de Markov. Também avalia somente (L), não os três componentes algébricos (T,S,B).

### Reprodutibilidade

- Script: `scripts/borromean_stage489_local_rewrite_state_peak.py`
- Certificado: `certificados/borromean_stage489_local_rewrite_state_peak.json`
- O script implementa a propagação de conectividade e a ação fiel de Artin sem importar os módulos anteriores de DP/Artin.


## 23. Stage490 — extensão da busca local para profundidade 4

A busca Stage489 foi estendida de profundidade 2 para profundidade 4, mantendo:
- a mesma palavra-base de 16 cruzamentos;
- os mesmos movimentos da apresentação de Artin;
- o mesmo teto de comprimento intermediário 18;
- avaliação do pico de estados para todos os cortes cíclicos.

A transição combinatória foi memoizada por ((	ext{partição},	ext{gerador},	ext{suavização})). A memoização é exata porque a próxima partição depende somente desses dados, não do histórico da palavra.

Resultados da BFS:
- novas palavras por camada: 90, 363, 3963, 12410;
- palavras distintas incluindo a raiz: 16827;
- arestas dirigidas geradas acumuladas: 52542;
- histograma de comprimentos: 10 palavras de comprimento 14, 617 de comprimento 16 e 16200 de comprimento 18.

Foram avaliados 301612 cortes cíclicos. Em todos, o pico de estados vivos foi exatamente 14. Assim, nenhuma das 16827 palavras examinadas possui corte cíclico com pico inferior a 14.

### Alcance e ressalvas

A equivalência de cada palavra à raiz decorre por indução sobre a BFS: cada aresta é uma aplicação contextual de uma relação definidora da apresentação de Artin ou de cancelamento/inserção livre. A auditoria Stage489 já comparou explicitamente as ações fiéis de Artin para todas as palavras até profundidade 2; Stage490 estende a enumeração por mais duas camadas usando as mesmas regras de aresta.

O resultado Stage490 não é um limite inferior global para (L). Ele não cobre profundidade maior que 4, comprimentos intermediários acima de 18, outras raízes/conjugados, nem movimentos de Markov. Também não recalcula os componentes (T,S,B).

### Artefatos reprodutíveis

- Script: `scripts/borromean_stage490_depth_four_local_rewrite_state_peak.py`
- Certificado: `certificados/borromean_stage490_depth_four_local_rewrite_state_peak.json`
- O script usa apenas a biblioteca padrão do Python.


## 24. Stage486 shard 0 — execução primária corrigida concluída

A execução corrigida do shard 0 terminou com sucesso, agora com o comparador de melhoria estrita limitado explicitamente aos quatro componentes do objetivo.

- Workflow: `49585695186`
- Job: `152688915288`
- Commit executado: `ff1c20523da9c4fdcb4e00d28e48ea0612b566d4`
- Artefato: `stage486-n4-depth2-shard-0of64`, ID `16904326485`
- SHA-256 do ZIP: `71ffdfb41b0efa7210e2ebc93d094e230c464f56e6f20a33cb8468f5e8faf88d`
- Status: sucesso; exit status 0.

O certificado registra:
- 8 raízes;
- 179 novos endpoints na camada 1 e 3566 na camada 2;
- 3745 endpoints somados;
- 6540 arestas dirigidas;
- 3753 classes cíclicas em cache;
- 116864 avaliações exatas de DP;
- perfil base e melhor perfil da vizinhança: `(66,7,5,14)`;
- zero raízes com melhoria estrita do objetivo de quatro componentes.

Este é o fechamento primário corrigido do shard 0. Ele concorda com a auditoria independente Stage487, que já havia reproduzido integralmente o shard 0 e aplicado o comparador matemático correto. O ZIP foi baixado e seu SHA-256 e conteúdo JSON foram conferidos localmente.

O shard 1 primário anterior também foi concluído com sucesso e sua auditoria independente concordou; a execução duplicada do shard 1 permanece redundante e ainda aparece em andamento sem atualização recente. Não é necessária para a evidência já obtida.


## 25. Stage491 — autômato de Catalan/Temperley–Lieb e limiar mínimo exato

Esta etapa substitui parte da evidência puramente experimental por um resultado combinatório finito e exato para o DP de colchete em quatro fios.

### Espaço de estados e operadores locais

Na ordem de fronteira “topo da esquerda para a direita, depois base da direita para a esquerda”, cada estado aberto é um emparelhamento não cruzado de oito terminais. Portanto, o número de estados possíveis é o número de Catalan
[
C_4=\frac{1}{5}\binom{8}{4}=14.
]

A tabela de transições foi construída explicitamente para os 14 emparelhamentos. Para cada cruzamento no gerador (\sigma_i^{\pm1}), as duas suavizações atuam como:
- (I): identidade sobre os emparelhamentos;
- (E): operador cap-cup (e_i) da álgebra de Temperley–Lieb, com laços fechados contabilizados separadamente.

Assim, ignorando momentaneamente os coeficientes Laurent, o conjunto de estados possíveis obedece a
[
S_{k+1}=S_k\cup e_i(S_k).
]
O sinal da cruzamento não altera esta atualização de conectividade; altera somente os pesos Laurent das duas suavizações.

A tabela completa dos 14 estados, seus emparelhamentos e as imagens (e_1,e_2,e_3), incluindo o número de laços fechados, está no certificado Stage491.

### Relações verificadas

A tabela satisfaz, em todos os 14 estados, as relações de Temperley–Lieb:
[
e_i^2=\delta e_i,\qquad
e_i e_{i+1}e_i=e_i,\qquad
e_1e_3=e_3e_1,
]
com (\delta=-A^2-A^{-2}). A primeira igualdade inclui exatamente um laço fechado adicional na segunda aplicação; as demais preservam também a contagem de laços.

### Limiar mínimo para atingir os 14 estados

O estado inicial é o emparelhamento vertical (P_{14}). Foi enumerado o autômato finito de subconjuntos alcançáveis sob os três operadores. O número de subconjuntos distintos em cada profundidade exata, de 0 a 6, é:
[
1,3,5,6,5,3,1.
]
O conjunto completo de 14 estados não aparece em nenhuma profundidade menor que 6. Na profundidade 6, aparece pela primeira vez. Exatamente 16 sequências de índices de geradores de comprimento 6 atingem o conjunto completo.

Para eliminar a possibilidade de que cancelamentos algébricos destruam estados, foi executado DP Laurent esparso exato para cada uma das 16 sequências e para todas as (2^6=64) escolhas de sinais. Total: 1024 execuções exatas. Em todas, depois da sexta cruzamento havia exatamente 14 estados com coeficiente Laurent não nulo.

### Teorema finito obtido

**Teorema (limiar de saturação do DP de colchete em quatro fios).** Para a representação de fronteira planar do colchete de Kauffman em quatro fios, são necessários pelo menos seis cruzamentos para que o DP alcance simultaneamente os 14 estados não cruzados possíveis. Esse limite é ótimo: há exatamente 16 padrões de índices de geradores com seis cruzamentos que atingem os 14 estados; para cada padrão, todas as 64 atribuições de sinais mantêm os 14 coeficientes não nulos na camada final.

A prova é uma enumeração exaustiva de um autômato finito de 14 estados/subconjuntos, acompanhada de verificação Laurent inteira para os casos mínimos. O certificado registra a tabela integral e os 16 padrões.

### O que o teorema não afirma

Este resultado prova que 14 é o teto exato e dá o comprimento mínimo para saturá-lo neste algoritmo de quatro fios. **Não** prova que todo representante de um dado nó ou enlace tenha pico mínimo 14, nem que a testemunha Borromeana seja globalmente ótima sob conjugação, Markov ou outras apresentações. O limite é sobre o DP de colchete em quatro fios, não sobre todos os algoritmos de invariantes.

### Artefatos

- Script: `scripts/borromean_stage491_catalan_temperley_lieb_minimal_saturation.py`
- Certificado: `certificados/borromean_stage491_catalan_temperley_lieb_minimal_saturation.json`


## 26. Stage492 — lema de corte cíclico para conjugados literais

Há uma observação algébrica simples, mas útil para separar o efeito de conjugação do efeito de reescritas internas. Para quaisquer palavras (\gamma,\beta), considere a representação literal do conjugado
[
w=\gamma\,\beta\,\gamma^{-1}.
]
O corte cíclico imediatamente após o prefixo (\gamma) é
[
\beta\,\gamma^{-1}\,\gamma,
]
que, após cancelamento livre, reduz exatamente a (\operatorname{red}(\beta)).

Logo, para qualquer quantidade (Q) calculada sobre os cortes cíclicos após redução livre,
[
\max_{c\text{ corte de }w} Q(\operatorname{red}(c))
\;\geq\;
Q(\operatorname{red}(\beta)).
]
Em particular, a maximização sobre cortes cíclicos impede que a simples inserção de um conjugador literal e seu inverso esconda o perfil da palavra-base: pelo menos um corte recupera a palavra-base livremente reduzida.

A testemunha armazenada tem comprimento bruto 16 e comprimento livremente reduzido 14; o lema recupera precisamente a versão reduzida, não a sequência bruta. Esse detalhe foi corrigido explicitamente no script/certificado.

### Verificação finita

Foram enumerados todos os conjugadores livremente reduzidos de comprimento até 4 em (B_4):
- comprimentos 0, 1, 2, 3, 4: 1, 6, 30, 150, 750;
- total: 937 conjugadores;
- os 937 cortes escolhidos reduzem exatamente à palavra-base livremente reduzida.

A verificação finita é apenas um teste do lema geral; a prova é a identidade de palavras acima.

### Limitação crucial

O lema vale para representantes escritos literalmente como (\gamma\beta\gamma^{-1}). Não demonstra que toda grafia equivalente por relações de trança possua um corte que recupere (\beta), nem que o máximo dos perfis seja invariante sob relações de Artin. Também não cobre movimentos de Markov. Portanto, ainda não estabelece um limite inferior global para a classe de conjugação ou para a classe de enlace.

### Artefatos

- Script: `scripts/borromean_stage492_literal_conjugate_cut_lemma.py`
- Certificado: `certificados/borromean_stage492_literal_conjugate_cut_lemma.json`


## 27. Stage493 — extensão a cinco fios e primeira prova combinatória para a estabilização

A análise foi estendida ao espaço de estados planar de cinco fios. O número de emparelhamentos não cruzados de dez terminais é
[
C_5=\frac{1}{6}\binom{10}{5}=42.
]
As quatro operações locais (e_1,e_2,e_3,e_4) foram construídas sobre os 42 estados e as relações de Temperley–Lieb foram verificadas em todos eles, incluindo a contagem de laços fechados.

### Limiar exato de saturação em cinco fios

A enumeração exata do autômato de subconjuntos partindo do emparelhamento vertical produziu:
[
1,4,13,28,48,70,90,105,114,118,119
]
subconjuntos distintos nas profundidades exatas 0 a 10. O maior número de emparelhamentos vivos em cada profundidade foi:
[
1,2,4,8,16,24,33,36,40,41,42.
]

O conjunto completo dos 42 estados não aparece em nenhuma profundidade menor que 10 e aparece na profundidade 10. A enumeração das (4^{10}) sequências de índices identifica exatamente 768 sequências mínimas que o atingem.

**Teorema finito (cinco fios).** No DP planar de colchete com cinco fios, são necessários pelo menos dez cruzamentos para que o conjunto de estados de conectividade alcance os 42 emparelhamentos não cruzados. O limite é ótimo e há exatamente 768 padrões mínimos de índices de geradores.

Este teorema é sobre conectividade alcançável. Diferentemente do Stage491 para quatro fios, ainda não foi feita a verificação Laurent exata para todas as atribuições de sinais dos 768 padrões. Portanto, não se afirma que os 42 coeficientes finais sejam todos não nulos em todos esses casos.

### Teste de uma estabilização de Markov da testemunha de quatro fios

Foi embutida a palavra-base de quatro fios no grupo de cinco fios e anexado o gerador positivo de estabilização (\sigma_4). O comprimento passa a 17. A sequência de números de estados vivos termina em 28:
[
1,2,4,8,10,13,13,13,14,14,14,14,14,14,14,14,14,28.
]

Assim, nesta estabilização específica, o pico de conectividade sobe de 14 para 28, mas não satura o teto de 42. Isso demonstra que a representação em cinco fios pode ter um perfil de largura diferente da representação em quatro fios; não se pode comparar diretamente os números 14 e 42 como se fossem o mesmo espaço de estados.

### Alcance e próximos testes

O resultado não minimiza sobre todas as posições possíveis da estabilização, sobre a estabilização negativa, nem sobre todas as conjugações e movimentos de Markov. A próxima etapa é comparar as duas estabilizações (\beta\sigma_4^{\pm1}), seus cortes cíclicos e as posições equivalentes de inserção, mantendo separados:
1. pico de estados de conectividade;
2. número de estados com coeficiente Laurent não nulo;
3. perfil completo ((T,S,B,L)).

### Artefatos

- Script: `scripts/borromean_stage493_five_strand_catalan_saturation.py`
- Certificado: `certificados/borromean_stage493_five_strand_catalan_saturation.json`


### Correção/expansão do teste de estabilização: cortes cíclicos

O primeiro cálculo olhou apenas a grafia escrita (\beta\sigma_4), cuja camada final contém 28 estados. Isso não basta para avaliar a medida definida como máximo sobre cortes cíclicos. Foram então avaliados os 17 cortes cíclicos da palavra estabilizada.

Os picos por índice de corte (0 a 16) são:
[
28,28,28,37,41,42,42,42,42,42,41,37,37,28,28,28,28.
]
Histograma: pico 28 em 7 cortes, 37 em 3, 41 em 2 e 42 em 5. Portanto, o máximo sobre os cortes cíclicos da estabilização positiva é **42**, saturando o espaço Catalan de cinco fios.

Essa observação corrige a leitura preliminar: a grafia não rotacionada termina com 28 estados, mas a estatística de máximo cíclico alcança 42. É precisamente por isso que a comparação deve usar o mesmo funcional (máximo sobre cortes), e não somente a camada final de uma grafia escolhida.

O teste ainda é específico à estabilização positiva (\beta\sigma_4); a estabilização negativa e a auditoria Laurent completa dos cinco fios permanecem pendentes.


## 28. Stage494 — auditoria Laurent exata das duas estabilizações de Markov

A análise de conectividade foi reforçada com o colchete de Kauffman completo, usando coeficientes inteiros Laurent e fechamento explícito dos diagramas.

Seja (\beta\in B_4) a palavra-base de 16 cruzamentos. Foram calculados:
[
\widehat{\beta\sigma_4},\qquad
\widehat{\beta\sigma_4^{-1}}
]
na representação de cinco fios. Para a convenção de suavizações adotada, os polinômios de colchete obedecem exatamente:
[
\langle\widehat{\beta\sigma_4}\rangle
=-A^3\langle\widehat\beta\rangle,
\qquad
\langle\widehat{\beta\sigma_4^{-1}}\rangle
=-A^{-3}\langle\widehat\beta\rangle.
]
A igualdade foi conferida termo a termo como dicionários esparsos de coeficientes inteiros, para todos os 17 cortes cíclicos de cada palavra estabilizada: 34 verificações exatas, todas aprovadas.

O colchete da palavra-base de quatro fios foi:
[
\begin{aligned}
\langle\widehat\beta\rangle={}&
3A^{14}-4A^{10}+5A^6-A^2+2A^{-2}+2A^{-6}\
&-3A^{-10}+4A^{-14}-4A^{-18}+2A^{-22}\
&-A^{-26}-A^{18}.
\end{aligned}
]
A soma dos sinais da palavra-base (writhe da apresentação) é 6.

### Efeito sobre a largura

Para a palavra-base em quatro fios, todos os 16 cortes cíclicos têm pico de conectividade 14.

Para ambas as estabilizações em cinco fios, os picos dos 17 cortes são:
[
28,28,28,37,41,42,42,42,42,42,41,37,37,28,28,28,28.
]
Logo, cinco cortes atingem o teto Catalan (C_5=42), e o máximo cíclico é 42 tanto na estabilização positiva quanto na negativa.

**Conclusão importante:** a mesma classe de fecho, relacionada pelas estabilizações de Markov, apresenta máximo de largura 14 na apresentação de quatro fios e 42 na apresentação estabilizada de cinco fios. Portanto, o pico (L) do DP não é um invariante topológico; depende da apresentação e do número de fios. Isso reforça que qualquer alegação de ótimo global precisa especificar exatamente a classe de apresentações e o funcional minimizado.

### Reprodutibilidade

- Script: `scripts/borromean_stage494_markov_stabilization_bracket_width.py`
- Certificado: `certificados/borromean_stage494_markov_stabilization_bracket_width.json`

O script é independente dos módulos de DP anteriores e implementa diretamente a propagação de partições, os pesos Laurent, os laços fechados e o fecho Markov.


## 29. Stage495 — auditoria crítica: os fechos Stage470 não são os anéis de Borromeu

Antes de continuar a busca por desestabilização, foi feita uma checagem topológica elementar que deveria ter precedido as otimizações: contar os componentes do fecho de cada palavra por meio dos ciclos da permutação de fios.

Para uma trança em (B_n), o número de componentes do fecho padrão é exatamente o número de ciclos da permutação subjacente. O sinal dos geradores não interfere nessa permutação.

### Resultado

| Testemunha Stage470 | Fios | Cruzamentos | Ciclos da permutação | Componentes do fecho |
|---|---:|---:|---|---:|
| n=2 | 2 | 32 | (0)(1) | 2 |
| n=3 | 3 | 24 | (0 1 2) | 1 |
| n=4 | 4 | 16 | (0 2 3)(1) | 2 |

Os anéis de Borromeu têm três componentes. Portanto, **nenhuma das três palavras Stage470 pode representar os anéis de Borromeu**. Em particular, a palavra de quatro fios usada nos Stages 492–494 fecha em duas componentes; suas estabilizações de Markov continuam fechando em duas componentes.

Como comparação, foi incluída a palavra de três fios
[
(\sigma_1\sigma_2^{-1})^3,
]
cuja permutação é a identidade e cujo fecho tem três componentes. Isso é somente uma candidata de comparação nesta auditoria; a contagem de componentes, sozinha, não prova que seu tipo de enlace seja Borromeano.

### Correção de escopo

Os resultados algébricos e computacionais anteriores não são descartados:
- os cálculos exatos de colchete da palavra Stage470 continuam válidos para o fecho de dois componentes que ela realmente define;
- as relações de Markov e a variação de largura 14 para 42 continuam válidas para essa classe de fecho;
- os teoremas Catalan/Temperley–Lieb sobre quatro e cinco fios continuam válidos como resultados do DP.

Mas esses resultados **não podem ser apresentados como resultados sobre os anéis de Borromeu**. A atribuição do nome “Borromean” à testemunha Stage470 foi um erro de identificação que esta auditoria detectou e corrige.

### Próximo protocolo obrigatório

Antes de retomar a otimização do enlace-alvo:
1. fixar uma trança candidata cujo fecho tenha três componentes;
2. conferir os números de enlace par a par (todos nulos para os anéis de Borromeu);
3. calcular um invariante capaz de distinguir o enlace de outros enlaces de três componentes com linking numbers nulos;
4. só então iniciar os perfis de largura e as buscas de Markov.

### Artefatos

- Script: `scripts/borromean_stage495_closure_component_audit.py`
- Certificado: `certificados/borromean_stage495_closure_component_audit.json`

Esta auditoria é deliberadamente conservadora: estabelece o número de componentes, não identifica por si só o tipo completo dos fechos.


### Refinamento: números de enlace da candidata de três componentes

Para a palavra de comparação ( (\sigma_1\sigma_2^{-1})^3 ), foi também rastreada a identidade dos fios em cada cruzamento e somados os sinais dos cruzamentos entre cada par de componentes. Os três números de enlace calculados são:
[
\operatorname{lk}(L_1,L_2)=
\operatorname{lk}(L_1,L_3)=
\operatorname{lk}(L_2,L_3)=0.
]
Assim, a candidata passa pelos dois testes elementares necessários: três componentes e números de enlace par a par nulos. Isso ainda não caracteriza os anéis de Borromeu: existem outros enlaces de três componentes com todos os números de enlace par a par nulos. É necessário um teste adicional, por exemplo o grupo do enlace/periferias ou um invariante de ordem superior apropriado.
