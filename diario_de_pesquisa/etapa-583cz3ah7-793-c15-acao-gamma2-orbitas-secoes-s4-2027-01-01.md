# AH.7.793-C15 — ação de Gamma(2) nas órbitas de seções de S4

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53137462110, job verify, etapa Verify Gamma(2) action on section H-orbits.

## Resultado

Os quatro geradores padrão usados para Gamma(2) em GL(2,Z),
\[
-I,\quad
\begin{pmatrix}1&2\\0&1\end{pmatrix},\quad
\begin{pmatrix}1&0\\2&1\end{pmatrix},\quad
\begin{pmatrix}-1&0\\0&1\end{pmatrix},
\]
agem trivialmente no conjunto das oito órbitas de seções sob H,
em todos os 21 casos: M1, k=1,…,8; M2/M3, k=2,…,8.

Como esses elementos geram Gamma(2), a ação de Gamma(2) no
conjunto de oito órbitas é trivial. Consequentemente, a ação
de C0 sobre esse conjunto fatora pelo quociente finito
C0/Gamma(2) nos casos de posto um.

Combinando com AH.792, a ação induzida do quociente residual
C0/Gamma(2) tem imagem V4≅C2×C2 e núcleo de ordem 2:
\[
C_0/\Gamma(2)\cong C_2^3
\longrightarrow V_4,
\qquad |\ker|=2.
\]
A imagem não é transitiva nas oito classes: sua ação tem órbitas
a determinar na etapa seguinte.

## Método e CI

Para cada caso, reconstruímos as 512 seções e as oito órbitas H.
Construímos o levantamento integral C de cada gerador de Gamma(2),
calculamos C L C^{-1} e verificamos que cada uma das oito classes
permanece fixa. A CI 53137462110 concluiu com sucesso nos 21 casos.

## Limites

O resultado classifica a ação de C0 no conjunto das oito órbitas
de seções módulo H, não a ação de C0 sobre cada uma das 512 seções.
Não classifica as classes de conjugação sob todo o núcleo K nem
sob Aut(N_v), e não identifica os modelos auxiliares com a colagem
topológica original C15. Wh(C15) permanece em aberto.

Verificador: verificadores/ah7793_c15_gamma2_trivial_action_on_sections.py.
Workflow: .github/workflows/ah7793-c15-gamma2-action-on-s4-sections.yml.
