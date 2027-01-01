# AH.7.853 — separação algébrica de raízes e cobertura das células abertas

**Data:** 01/01/2027  
**Escopo:** pares de segmentos não adjacentes do mesmo fio na candidata PL linear TN-V-008.  
**Estado:** verificador implementado; CI pendente.

A auditoria identificou uma questão de completude na construção anterior das células: intervalos isolantes provenientes de polinômios diferentes podem sobrepor-se mesmo quando representam raízes algébricas distintas. Unir esses intervalos sem primeiro decidir igualdade pode deixar uma região temporal não amostrada entre raízes distintas.

A AH.853 trata esse ponto explicitamente. Para cada par de segmentos, recolhe os intervalos isolantes de todos os quatro determinantes. Usa o máximo divisor comum para reconhecer raízes compartilhadas e refina intervalos de raízes distintas até obter separação estrita. Só então constrói e amostra cada célula complementar. Também reavalia os diagramas extremos com teste fechado de interseção, incluindo casos colineares.

**Limite:** o resultado será uma certificação da cobertura temporal para os pares não adjacentes de um mesmo fio e dos quatro determinantes usados. Não resolve automaticamente eventos entre fios diferentes, nem a isotopia ambiente.

Verificador: `verificadores/tn_v_008_root_separation_coverage.py`. Workflow: `.github/workflows/tn-v-008-root-separation-coverage.yml`.
