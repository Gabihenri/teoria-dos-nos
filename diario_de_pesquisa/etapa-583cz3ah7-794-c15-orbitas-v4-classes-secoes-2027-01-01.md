# AH.7.794-C15 — órbitas da imagem V4 nas oito classes de seções

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53137692349, job verify, etapa Verify V4 orbits on eight section classes.

## Resultado

A imagem residual V4≅C2×C2 atua sobre as oito órbitas de seções
sob H com exatamente duas órbitas, ambas de tamanho quatro:
\[
8=4+4.
\]
A ação é livre e sem pontos fixos não triviais. Assim, após
conjugação pelo núcleo K=H×C0, as oito classes módulo H
se agrupam em exatamente duas classes de órbita para a ação
de C0, nos 21 modelos/parâmetros estudados.

As quatro permutações, na rotulagem canônica do verificador,
são:
(0 1 2 3 4 5 6 7) (identidade),
(0 2)(1 3)(4 6)(5 7),
(0 5)(1 4)(2 7)(3 6),
(0 7)(1 6)(2 5)(3 4).
As três não identidades são involuções sem pontos fixos e
comutam; portanto formam V4 e agem regularmente em cada
uma das duas órbitas de quatro elementos.

## CI e alcance

A CI 53137692349 concluiu com sucesso e verificou o mesmo
padrão nos 21 casos: M1, k=1,…,8; M2/M3, k=2,…,8.
A ação de Gamma(2) já havia sido verificada trivial na AH.793,
de modo que o cálculo residual de V4 controla a ação de C0
no conjunto das oito classes módulo H.

Isso classifica as seções de S4 sob conjugação pelo núcleo
K=H×C0, no nível de classes de H. Não classifica a ação de
todo Aut(N_v) sobre as seções, nem estende o resultado aos
grupos topológicos originais C15. Wh(C15) permanece em aberto.

Verificador: verificadores/ah7792_c15_residual_c0_action_on_sections.py.
Workflow: .github/workflows/ah7794-c15-residual-v4-orbits-sections.yml.
