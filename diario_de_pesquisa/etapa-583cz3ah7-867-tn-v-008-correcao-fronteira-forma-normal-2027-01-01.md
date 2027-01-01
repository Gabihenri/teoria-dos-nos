# AH.7.867 — correção de fronteira para a forma normal

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.866 mostrou que o cisalhamento (F_t(x,y,z)=(x,y+t z(z-1)/2,z)) desloca os extremos compactos de C. A AH.867 testa uma correção dependente de x:
\[
\widetilde F_t(x,y,z)=
\left(x, y+t(1-4x^2)\frac{z(z-1)}2,z\right).
\]
Como (1-4x^2=0) em (x=\pm1/2), e (z(z-1)/2=0) em (z=0,1), essa transformação fixa os seis extremos de A, B e C. Seu jacobiano é identicamente 1 e a inversa é obtida subtraindo o mesmo termo.

A imagem do fio C passa a ser
\[
C_t(x)=(x,-x+t(1-4x^2),-1).
\]
Os cruzamentos projetados satisfazem (x_{AB}=0), (x_{AC}=t(1-4x_{AC}^2)) e (2x_{BC}=t(1-4x_{BC}^2)). A rotina verifica exatamente, para (t=\pm1/4), a existência de uma única raiz interior em cada par AC e BC, distinta de 0 e uma da outra.

**Limite:** esta família corrigida fixa a fronteira, mas altera as coordenadas dos cruzamentos em relação à forma normal linear anterior. A etapa não identifica a família corrigida com o SVG TN-V-008 nem com a candidata PL da AH.858. A unicidade das raízes é verificada para os dois parâmetros dos painéis, não ainda como um teorema global para todo o intervalo temporal.

Verificador: `verificadores/tn_v_008_endpoint_fixed_normal_form.py`. Workflow: `.github/workflows/tn-v-008-endpoint-fixed-normal-form.yml`.


## Resultado da CI — 01/01/2027

CI AH.867 `53199263544`: **success**. A transformação corrigida
\[
\widetilde F_t(x,y,z)=\left(x,y+t(1-4x^2)\frac{z(z-1)}2,z\right)
\]
fixa os seis extremos marcados. Seu jacobiano é identicamente 1 e a inversa é explícita. A imagem de C é (C_t(x)=(x,-x+t(1-4x^2),-1)). Para (t=-1/4), os cruzamentos têm (x_{AB}=0), (x_{AC}=1/2-\sqrt2/2), (x_{BC}=1-\sqrt5/2). Para (t=1/4), têm (x_{AB}=0), (x_{AC}=-1/2+\sqrt2/2), (x_{BC}=-1+\sqrt5/2). Em ambos os painéis, os três valores são distintos e os dois cruzamentos AC e BC são interiores ao intervalo.

A CI certifica uma família ambiente com fronteira marcada fixa e os dois painéis amostrados. A correção altera as coordenadas dos cruzamentos em relação à forma normal linear da AH.862; a identificação com a candidata PL do SVG permanece aberta.
