# AH.7.869 — comparação dos sinais orientados e das alturas dos cruzamentos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.859 comparou a ordem dos cruzamentos e a informação de sobrepassagem. A AH.869 acrescenta o sinal orientado de cada cruzamento. Para cada par rotulado AB, AC e BC, fixa-se a orientação dos fios do extremo marcado esquerdo ao direito e calcula-se o sinal do determinante dos vetores tangentes na projeção:
\[
\operatorname{sgn}\det(v_a,v_b).
\]

No SVG transportado ao disco comum, os vetores são extraídos dos segmentos incidentes ao ponto de cruzamento. Se o evento ocorre num vértice PL, são testados os germes de entrada e saída; exige-se que todas as combinações tenham o mesmo sinal não nulo, para que o sinal local seja bem definido apesar do canto poligonal.

Na forma normal corrigida da AH.867, os vetores são obtidos por derivação exata de A(x)=(x,0), B(x)=(x,x) e C_t(x)=(x,-x+t(1-4x^2)), avaliados no cruzamento correspondente. A comparação é feita com t=+1/4 para SVG Before e t=-1/4 para SVG After, conforme AH.859.

**Critério:** os três sinais orientados devem coincidir em cada painel, e a hierarquia espacial deve ser A>B>C em ambos os modelos.

**Limite:** a coincidência dos sinais e alturas, junto com a ordem já certificada, estabelece equivalência combinatória orientada dos diagramas. Não constrói uma conjugação ambiente ponto a ponto nem uma isotopia entre as duas realizações geométricas.

Verificador: `verificadores/tn_v_008_oriented_crossing_comparison.py`. Workflow: `.github/workflows/tn-v-008-oriented-crossing-comparison.yml`.


## Resultado da CI — 01/01/2027

CI AH.869 `53200252729`: **success**. Em ambos os painéis, os sinais dos determinantes orientados dos pares AB, AC e BC coincidem entre o SVG transportado e a forma normal corrigida: AB (+1), AC (-1), BC (-1). A verificação do SVG testa todos os germes incidentes quando um cruzamento está em vértice PL e exige independência do sinal em relação ao ramo de entrada/saída. A hierarquia de alturas também coincide: A>B>C.

O resultado, combinado com AH.859 e AH.868, estabelece concordância dos diagramas rotulados quanto à ordem dos eventos em cada fio, aos sinais orientados e à informação over/under nos dois painéis. Não fornece uma conjugação ambiente ponto a ponto nem uma isotopia entre as duas realizações geométricas.
