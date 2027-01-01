# AH.7.866 — auditoria do movimento da fronteira na forma normal

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; resultado pendente.

A AH.862 mostrou que a transformação ambiente
\[
F_t(x,y,z)=(x,y+t z(z-1)/2,z)
\]
leva (C_0) a (C_t), mantendo A e B. A AH.866 verifica uma condição que precisa ser separada da existência de isotopia ambiente: se a transformação fixa os seis extremos de uma versão compacta dos três fios.

Tomando os segmentos de parâmetro (x\in[-1/2,1/2]), os extremos de A e B permanecem fixos. Como o fio C está no nível (z=-1), tem-se (z(z-1)/2=1); logo os dois extremos de C deslocam-se por ((0,t,0)).

**Consequência:** a transformação é uma isotopia ambiente da configuração não marcada, mas não é relativa aos seis extremos marcados. A AH.862 não deve ser citada como prova de isotopia relativa à fronteira para o tangle compacto. A candidata PL da AH.858, que mantém os seis extremos fixos, é uma construção separada e não foi invalidada por esta observação.

Verificador: `verificadores/tn_v_008_normal_form_boundary_motion.py`. Workflow: `.github/workflows/tn-v-008-normal-form-boundary-motion.yml`.


## Resultado da CI — 01/01/2027

CI AH.866 `53198725567`: **success**. A conta exata confirma deslocamento nulo nos quatro extremos de A e B e deslocamento ((0,t,0)) em ambos os extremos de C. Portanto, para (t\ne0), a transformação não é identidade na fronteira marcada de seis pontos. A primeira execução falhou por coerção numérica em ponto flutuante no próprio verificador; o código foi corrigido para usar racionais exatos e a execução posterior passou. O resultado matemático é a retificação de escopo descrita acima.
