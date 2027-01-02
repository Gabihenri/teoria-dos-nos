# AH.7.889 — reconciliação diagnóstica entre os livros de eventos

**Data:** 02/01/2027  
**Escopo:** comparação reprodutível entre AH.856 (agrupamento por ponto algébrico) e AH.847 (reconciliação com incidência em segmentos finitos).  
**Estado:** diagnóstico atualizado no commit `d819381`; nova CI pendente. A conclusão matemática permanece aberta.

## Motivação

Os registros existentes apresentam uma divergência de escopo que não pode ser ignorada. A primeira versão da AH.856 registrava 108 instantes algébricos, 10 incidências de extremos em segmentos opostos e cinco pontos geométricos únicos. Após corrigir o predicado, a CI `53231667434` validou **108 instantes, 4 instantes com incidência finita, 8 registros e 4 pontos geométricos únicos**. Já a AH.847, ao reconciliar o livro global de determinantes com o verificador de segmentos finitos, reporta 214/214 registros de raízes sem interseção em segmentos finitos.

Essas afirmações não são automaticamente contraditórias: os procedimentos podem estar testando objetos diferentes, agrupando raízes de modo distinto ou aplicando predicados de incidência diferentes. Mas, até que os registros sejam ligados um a um, não se pode usar a AH.856 para classificar nascimentos/desaparecimentos de cruzamentos nem usar a AH.847 para descartar os cinco pontos-evento.

## Verificação implementada

O verificador executa novamente os dois pipelines, extrai os invariantes publicados por cada um e confirma que a divergência é reproduzível. Ele não escolhe um resultado como correto e não altera os dados científicos de origem.

Verificador: `verificadores/tn_v_008_event_ledger_discrepancy.py`.  
Workflow: `.github/workflows/tn-v-008-event-ledger-discrepancy.yml`.

## Resultado esperado e limites

A nova CI deve confirmar os totais corrigidos da AH.856 (108 / 4 / 8 / 4) e reproduzir a saída da AH.847 (214/214 registros sem interseção finita). Se ambos forem reproduzidos, a saída marca **DISCREPANCY CONFIRMED** como diagnóstico, não como falha matemática resolvida.

A próxima investigação deve mapear os quatro pontos-evento aos determinantes, intervalos algébricos e índices de segmentos que os originaram. O commit `d819381` atualizou o verificador AH.889 para os totais corrigidos; a CI anterior falhou porque ainda exigia cinco pontos/dez incidências, e a nova execução precisa ser conferida. A comparação AH.890 encontrou 214 incidências colineares: o produto escalar aceitou 10 casos e o teste coordenado zero; os dez casos são falsos positivos do primeiro critério, não evidência de uma equivalência entre os testes. A CI AH.890 também precisa ser reexecutada e conferida. A divergência entre os pipelines não está resolvida. A AH.854 permanece não homologada; nenhum nascimento/morte de cruzamento, tangência ou equivalência ambiente é afirmado nesta etapa.


## Estado após a reversão — 02/01/2027

A tentativa de corrigir a chamada de `sign_at_root` no commit `d2766bf` trocou indevidamente a ordem dos argumentos e causou falha de execução; foi revertida no commit `577c14d`. As CIs AH.856 `53232525514`, AH.889 `53232525806` e AH.890 `53232525525` passaram no commit de reversão. A conclusão permanece **DIVERGÊNCIA ABERTA**. AH.856 agrupa raízes globais e contatos por coordenadas; AH.841 percorre raízes por determinante fonte. A aprovação das duas CIs não estabelece equivalência de enumeração nem de predicados. Próxima auditoria: gerar um ledger canônico por par de fios, índices de segmentos, polinômio fonte, intervalo isolador e as quatro orientações; agrupar raízes comuns com certificado exato e avaliar os quatro predicados coordenados nos mesmos objetos. Só então reconciliar eventos. AH.854 permanece não homologada.


## Esclarecimento após AH.891 — 02/01/2027

A frase histórica acima que descreve a divergência como aberta deve ser lida com escopo preciso. A AH.891 corrigiu e reconciliou os sinais de orientação e os produtos coordenados nos **mesmos 108 grupos de raízes e 214 combinações segmento-raiz**; ambas as rotinas aceitaram os mesmos oito registros de contato finito. A AH.889, no estado atual do verificador, também confirma os totais 108 / 4 / 8 / 4 e 0 / 8 / 206 / 214.

Portanto, não permanece uma divergência de implementação do predicado para os registros examinados. O que continua em aberto é a **exaustividade e correspondência integral dos inventários**: demonstrar que o conjunto de raízes/eventos cobre todo o domínio temporal relevante, mapear cada registro-fonte com certificado algébrico canônico e justificar que nenhum evento foi omitido. A AH.891 não resolve essa questão de cobertura. AH.854 permanece não homologada; não se conclui constância global do diagrama nem isotopia ambiente.
