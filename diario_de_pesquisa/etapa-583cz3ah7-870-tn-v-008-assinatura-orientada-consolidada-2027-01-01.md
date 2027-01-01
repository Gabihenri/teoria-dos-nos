# AH.7.870 — certificado consolidado da assinatura orientada dos diagramas extremos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

Esta etapa consolida, sem ampliar indevidamente seu alcance, os dados de AH.859, AH.868 e AH.869 para os dois diagramas extremos do TN-V-008 e a forma normal corrigida da AH.867.

Para o painel Before, comparado a (t=+1/4), a ordem dos cruzamentos ao longo dos fios é:
- A: AB, AC;
- B: AB, BC;
- C: BC, AC.

Para o painel After, comparado a (t=-1/4):
- A: AC, AB;
- B: BC, AB;
- C: AC, BC.

Em ambos os painéis, os sinais orientados na ordem dos pares AB, AC, BC são (+1,-1,-1). A hierarquia estrita de alturas é A>B>C. A ordem de eventos em cada fio se inverte entre os painéis.

O verificador reexecuta os cálculos exatos sobre os caminhos PL transportados ao disco comum e sobre as equações da forma normal corrigida. Assim, a concordância de ordem, sinais e alturas é conferida em um único teste reprodutível.

**Escopo:** certificado de assinatura combinatória orientada dos diagramas extremos. Não prova homeomorfismo planar que preserve os cruzamentos rotulados (a AH.861 encontrou obstrução para essa exigência), nem conjugação ambiente ponto a ponto entre o SVG e a forma normal. A isotopia ambiente relativa aos seis extremos da candidata PL explícita é o resultado separado da AH.858.

Verificador: `verificadores/tn_v_008_consolidated_oriented_signature.py`. Workflow: `.github/workflows/tn-v-008-consolidated-oriented-signature.yml`.
