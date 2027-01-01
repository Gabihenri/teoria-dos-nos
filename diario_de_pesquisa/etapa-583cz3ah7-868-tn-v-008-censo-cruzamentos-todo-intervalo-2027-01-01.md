# AH.7.868 — censo de cruzamentos para todo o intervalo de parâmetros

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

Para a família corrigida da AH.867, os cruzamentos AC e BC são determinados por
\[
t=\frac{x}{1-4x^2},\qquad
t=\frac{2x}{1-4x^2}.
\]
Em ((-1/2,1/2)), ambas as funções são estritamente crescentes, pois suas derivadas são, respectivamente,
\[
\frac{1+4x^2}{(1-4x^2)^2},\qquad
\frac{2(1+4x^2)}{(1-4x^2)^2}.
\]
Seus limites nos extremos são (-\infty) e (+\infty). Portanto, para todo t real, cada equação possui exatamente uma raiz no intervalo aberto. Em particular, isso vale em todo (t\in[-1/4,1/4]).

A comparação (f_2=2f_1) e a monotonicidade estrita dão a ordem:
- (t<0): (x_{AC}<x_{BC}<0=x_{AB});
- (t>0): (0=x_{AB}<x_{BC}<x_{AC});
- (t=0): os três cruzamentos coincidem em (x=0), formando um único ponto triplo na projeção.

As diferenças de inclinação nos eventos AC e BC são não nulas, logo os cruzamentos são transversais para (t\ne0); em (t=0), as três retas têm inclinações distintas (0,1,-1). Os níveis espaciais distintos (z_A=1,z_B=0,z_C=-1) impedem interseção tridimensional no evento triplo.

O verificador também confere a transformação ambiente da AH.867, com determinante jacobiano 1. O certificado analítico de monotonicidade e limites cobre todo o intervalo, não apenas amostras.

**Limite:** a etapa é sobre a família corrigida da forma normal. Não a identifica com a candidata PL do SVG TN-V-008.

Verificador: `verificadores/tn_v_008_all_parameter_crossing_census.py`. Workflow: `.github/workflows/tn-v-008-all-parameter-crossing-census.yml`.
