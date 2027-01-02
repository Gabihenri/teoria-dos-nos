# Etapa AH.7.890 — correção da asserção reconciliada

A execução 53241671571 confirmou 214 casos examinados, 8 incidências finitas pelo predicado coordenado e os mesmos 8 registros aceitos pelo helper AH.841. Não houve divergência entre os predicados. A falha da CI foi exclusivamente a asserção obsoleta `coordinate_true==0`. Ela foi atualizada para 8, mantendo a contagem de casos e a enumeração dos oito registros no log. O teste continua limitado a raízes compartilhadas já enumeradas; não prova exaustividade temporal nem homologa AH.854.
