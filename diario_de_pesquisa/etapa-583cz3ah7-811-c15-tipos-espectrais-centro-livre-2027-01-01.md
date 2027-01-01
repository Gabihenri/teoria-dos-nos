# AH.7.811-C15 — tipos espectrais das ações no centro livre

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53144499659, job verify, etapa Verify free-center spectral types.

## Resultado

Para cada par de matrizes (U_r,U_s) associado às 1024
seções enumeradas em M2/M3, k=1, classificamos os tipos
espectrais por determinante e discriminante exatos.

Em ambos os modelos:
- 512 pares têm tipo (elíptica, reflexão);
- 512 pares têm tipo (reflexão, reflexão).

Não apareceram pares com U_s hiperbólica, nem matrizes
parabólicas na coleção examinada. Para det(U)=−1 e
tr(U)=0, os autovalores são +1 e −1, justificando o rótulo
reflexão. Para det(U)=1 e discriminante negativo, o tipo
é elíptico.

CI 53144499659: sucesso; 2048 pares de matrizes
(1024 por modelo) classificados por aritmética inteira.

## Interpretação

A classificação espectral real reduz as três assinaturas
conjuntas da AH.810 a dois padrões espectrais. Logo, a
terceira distinção da AH.810 não é distinguida pelo tipo
espectral individual do par. A mesma distribuição ocorre
em M2 e M3.

## Limites

Tipo espectral é invariante sob conjugação real e é
grosseiro; não classifica conjugação simultânea integral
por Γ(2). O resultado cobre somente as seções enumeradas
em M2/M3, k=1, e não decide cisão integral nem Wh(C15).
