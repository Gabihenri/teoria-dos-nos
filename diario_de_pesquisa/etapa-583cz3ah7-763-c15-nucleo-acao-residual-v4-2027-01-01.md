# AH.7.763-C15 — núcleo da ação residual e quociente S4/V4

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53127275346`; job `verify` e etapa `Verify residual conjugation action` concluídos com sucesso).

Nos casos com \(\dim W=1\), as etapas AH.756 e AH.762 dão
\[
G\cong S_4,\qquad
\operatorname{im}(G\to\operatorname{Aut}(C_0/\Gamma(2)))\cong S_3.
\]
Como a imagem tem ordem 6 e \(|G|=24\), o núcleo tem ordem 4.
O único subgrupo normal de ordem 4 em \(S_4\) é o grupo de Klein
\(V_4\). Logo a ação residual fatoriza pelo quociente
\[
S_4/V_4\cong S_3.
\]

O verificador foi reforçado para calcular o núcleo explicitamente,
testar que tem quatro elementos, que todos têm ordem no máximo 2,
que comutam e que é normal em G. Isso certifica a identificação
com V4 nos casos não triviais. Para M2/M3 com k=1, o quociente
residual já é trivial (G é D8).

## Limite

A identificação do núcleo da ação sobre o quociente finito
C0/Gamma(2) não determina a ação de V4 ou de G sobre o subgrupo
infinito Gamma(2). Não decide a cisão de E/H nem da extensão integral.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`
(com auditoria adicional do núcleo V4).
