# AH.7.852 — certificado exato das células temporais abertas

**Data:** 01/01/2027  
**Escopo:** pares de segmentos não adjacentes do mesmo fio na candidata PL linear TN-V-008.  
**Estado:** verificador implementado; CI pendente.

A AH.851 classificou os instantes algébricos presentes na lista atual. A AH.852 trata os intervalos abertos complementares: para cada par de segmentos, isola as raízes dos quatro determinantes de orientação, une os intervalos isolantes e escolhe um racional em cada célula aberta. Como nenhum determinante se anula dentro da célula, seus sinais são constantes nela. O critério estrito de cruzamento próprio pode, portanto, ser decidido pelo sinal exato no racional escolhido.

A rotina rejeita polinômios de orientação identicamente nulos, verifica também os diagramas extremos (t=0,1) e registra qualquer célula com cruzamento próprio.

**Limite:** a conclusão depende da lista de raízes dos quatro determinantes de orientação para os pares finitos considerados. Não é, por si só, uma prova da exaustividade de toda a análise geométrica da isotopia, nem certifica a extensão ambiente.

Verificador: `verificadores/tn_v_008_self_intersection_open_cells.py`. Workflow: `.github/workflows/tn-v-008-self-intersection-open-cells.yml`.
