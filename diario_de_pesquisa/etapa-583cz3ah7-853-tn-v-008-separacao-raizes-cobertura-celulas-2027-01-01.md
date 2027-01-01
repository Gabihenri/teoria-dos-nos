# AH.7.853 — separação algébrica de raízes e cobertura das células abertas

**Data:** 01/01/2027  
**Escopo:** pares de segmentos não adjacentes do mesmo fio na candidata PL linear TN-V-008.  
**Estado:** verificador implementado; CI pendente.

A auditoria identificou uma questão de completude na construção anterior das células: intervalos isolantes provenientes de polinômios diferentes podem sobrepor-se mesmo quando representam raízes algébricas distintas. Unir esses intervalos sem primeiro decidir igualdade pode deixar uma região temporal não amostrada entre raízes distintas.

A AH.853 trata esse ponto explicitamente. Para cada par de segmentos, recolhe os intervalos isolantes de todos os quatro determinantes. Usa o máximo divisor comum para reconhecer raízes compartilhadas e refina intervalos de raízes distintas até obter separação estrita. Só então constrói e amostra cada célula complementar. Também reavalia os diagramas extremos com teste fechado de interseção, incluindo casos colineares.

**Limite:** o resultado será uma certificação da cobertura temporal para os pares não adjacentes de um mesmo fio e dos quatro determinantes usados. Não resolve automaticamente eventos entre fios diferentes, nem a isotopia ambiente.

Verificador: `verificadores/tn_v_008_root_separation_coverage.py`. Workflow: `.github/workflows/tn-v-008-root-separation-coverage.yml`.


## Resultado homologado da CI — 01/01/2027

Workflow AH.853, run `53195393518`: **success**. A rotina reconciliou 59 registros de raízes com 59 raízes algébricas distintas após teste de igualdade por máximo divisor comum. Os intervalos isolantes de raízes distintas foram refinados até separação estrita. Foram então certificadas 228 células temporais abertas, com zero amostras de orientação-zero, zero cruzamentos próprios, zero polinômios persistentemente nulos e zero interseções nos diagramas extremos.

A AH.853 corrige a fragilidade metodológica identificada na AH.852: não basta unir intervalos isolantes sobrepostos sem decidir se as raízes são iguais. A nova rotina decide igualdade algébrica e só constrói células entre intervalos estritamente separados. A conclusão, combinada com AH.851, sustenta ausência de auto-interseção para os pares não adjacentes do mesmo fio na candidata linear e na lista completa de raízes dos quatro determinantes considerados.

**Limite:** a conclusão é restrita à auto-interseção de cada fio. A auditoria de eventos entre fios diferentes, a preservação dos cruzamentos entre os três fios e a prova de isotopia ambiente continuam separadas.
