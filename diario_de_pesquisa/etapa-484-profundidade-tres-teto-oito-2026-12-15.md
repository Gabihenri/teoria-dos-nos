# Etapa 484 — profundidade três com teto de comprimento oito

Data: 2026-12-15  
Base: etapa 483 homologada, com 20/20 shards e auditoria independente dos hashes.

## Pergunta

A ausência de melhoria estrita observada na etapa 483 persiste ao aumentar a profundidade da busca em largura de dois para três, mantendo constante o teto intermediário de comprimento oito e o mesmo conjunto de raízes shortlex de comprimento até quatro?

## Protocolo

- Mesmas raízes shortlex e mesma deduplicação pela ação fiel de Artin da etapa 483.
- Mesmas relações da apresentação padrão de Artin e inserções/cancelamentos livres.
- Profundidade BFS aumentada para três.
- Teto de comprimento intermediário mantido em oito.
- Dois fios: quatro shards; três fios: dezesseis shards.
- Cada aresta será verificada pela ação fiel de Artin; os extremos serão comparados à raiz.
- Preservação exata do bracket de fecho e avaliação de todos os cortes cíclicos.

## Risco computacional

A etapa 483 acumulou 19.720 extremos de segunda camada somados por raiz no caso de três fios. A terceira camada pode crescer rapidamente. O workflow usa shards independentes, timeout de 120 minutos por job e não cancela execuções em andamento. Os resultados serão agregados apenas após a inspeção de todos os certificados.

## Limites

Mesmo que todos os shards passem, o resultado será limitado à profundidade três, teto oito, raízes de comprimento até quatro e dois/três fios. Não será uma prova de otimalidade global, nem incluirá solução geral do problema de conjugação ou movimentos de Markov.

## Estado inicial

Branch experimental: stage484-artin-depth-three-length-eight. A branch main não será modificada.



## Auditoria parcial — quatro shards de dois fios

Os quatro shards de dois fios concluíram com sucesso. Os quatro certificados foram baixados, inspecionados e passaram em todos os controles internos. A enumeração independente reproduziu as cardinalidades e os quatro hashes SHA-256 das partições de raízes.

Totais parciais (que neste caso cobrem integralmente as nove raízes de dois fios):

- 9 raízes;
- 394 extremos não triviais somados por raiz;
- 996 transições dirigidas;
- 1.680 inserções livres podadas pelo teto oito;
- 18.064 cortes cíclicos perfilados;
- 18.392 avaliações DP exatas;
- 0 raízes com melhoria estrita.

Distribuição de extremos novos por camada BFS, somada por raiz: camada 1 = 38; camada 2 = 154; camada 3 = 202. A comparação com a etapa 483 mostra que a terceira camada acrescentou 202 extremos neste conjunto, e que a expansão passou a podar inserções livres por causa do teto oito. Não houve melhoria estrita.

Os 16 shards de três fios ainda estão em execução. Portanto, não há conclusão agregada da etapa 484.


## Fechamento e auditoria final — 15/12/2026

A execução GitHub Actions [run 49571057616](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49571057616) terminou com **20/20 jobs concluídos e 20/20 em sucesso**, sem falhas. O shard 5 de três fios concluiu e seu artefato foi baixado e inspecionado.

### Auditoria independente do shard 5 (três fios)

- 7 representantes; 2.639 extremos não triviais somados por raiz;
- 7.225 transições dirigidas;
- 38.368 inserções livres podadas pelo teto de comprimento oito;
- 103.790 cortes cíclicos perfilados e 104.006 avaliações DP exatas;
- 0 raízes com melhoria estrita;
- perfil canônico e perfil na vizinhança limitada iguais a (59, 17, 9, 5).

Os controles internos do certificado passaram: preservação exata dos brackets de fecho, igualdade dos extremos à raiz pela ação fiel de Artin, verificação das arestas, contabilização das palavras brutas e teste da largura selecionada. A enumeração independente reproduziu os sete representantes e o SHA-256 c375fbe47b8607aff9fff0ec84bf1c8b97feaaf66607ba08aebbc254a4778396.

### Agregação final

**Dois fios (4/4 shards; conjunto completo das 9 raízes):** 394 extremos somados por raiz, 996 transições, 1.680 inserções podadas, 18.064 cortes cíclicos, 18.392 avaliações DP e zero melhorias estritas.

**Três fios (16/16 shards; 115 representantes):** 39.754 extremos somados por raiz, 109.482 transições dirigidas, 633.696 inserções podadas, 1.557.524 cortes cíclicos, 1.561.064 avaliações DP e zero melhorias estritas.

Os totais de extremos e transições são somas por raiz/shard, não cardinalidades de uma união global de estados. Os perfis vencedores reportados pelos certificados permanecem (59, 17, 9, 5); isso significa ausência de melhoria estrita dentro da vizinhança finita examinada, não otimalidade global.

### Conclusão e limites

A Etapa 484 está **computacionalmente concluída e auditada no escopo declarado**: profundidade BFS 3, comprimento intermediário máximo 8, raízes shortlex na bola de palavras de comprimento 4 e tranças de 2 e 3 fios. A apresentação de Artin usada é a apresentação padrão completa, mas a busca não percorre suas classes de equivalência completas. Não foram incluídos solucionador geral de conjugação nem movimentos de Markov. Portanto, o resultado não prova equivalência geral nem otimalidade global.

A branch main permaneceu inalterada. Diário e índice são atualizados somente nesta branch experimental.
