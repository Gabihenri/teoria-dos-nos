# AH.7.854 — reconciliação diagnóstica do ledger global (2027-01-02)

## Execução

Workflow: `53244665961` — **success**.  
Commit executado: `17b6c4eb2c4115ef0cbfaa6725b4c70b6a8272b2`.  
Script: `verificadores/tn_v_008_interstrand_global_event_ledger.py`.

## Totais reproduzidos

- 214 registros locais de pares de segmentos;
- 108 tempos algébricos globais distintos;
- 8 incidências de contato em raízes algébricas interiores;
- 4 contatos nos tempos de fronteira (t=0,1);
- 12 contatos totais sob a contagem original;
- 16 mudanças de estado de pares de segmentos.

A soma (8+4=12) reconcilia a contagem total de contatos previamente reportada. As 16 mudanças de estado são uma observável distinta e não devem ser interpretadas como uma contagem de contatos nem emparelhadas individualmente com eles.

## Exemplos de incidência transferida

O ledger registra, entre outros, tempos globais em que segmentos adjacentes do mesmo par de curvas trocam a incidência de contato, com duas incidências locais e duas mudanças de estado no mesmo agrupamento global. Isso é compatível com a distinção entre evento geométrico global e registros locais de pares de segmentos.

## Limites

Este workflow é diagnóstico. Não executa nem substitui todas as asserções da auditoria original AH.854, não altera seus critérios de aceitação e não homologa a etapa. A AH.854 permanece **NÃO HOMOLOGADA** até que a auditoria original seja executada e todos os critérios sejam satisfeitos sem relaxamento.

A CI valida a execução do ledger nesta revisão; não constitui, por si só, prova topológica de isotopia ambiente nem classificação completa de eventos degenerados.
