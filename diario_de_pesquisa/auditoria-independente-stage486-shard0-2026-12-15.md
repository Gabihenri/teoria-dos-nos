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
