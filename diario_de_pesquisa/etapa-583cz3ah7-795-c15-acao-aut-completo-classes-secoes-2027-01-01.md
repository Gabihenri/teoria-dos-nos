# AH.7.795-C15 — ação de Aut(N) nas duas classes de seções

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53138208326, job verify, etapa Verify full Aut action on two K-orbits.

## Resultado

A ação induzida pelo quociente completo G=Aut(N)/K≅S4
nas duas classes de seções sob conjugação por K é trivial,
nos 21 casos cobertos:
M1, k=1,…,8; M2/M3, k=2,…,8.

Para cada um dos 24 elementos g∈G, escolhemos um levantamento
integral a_g e calculamos a seção normalizada
\[
s^{a_g}(h)=a_g\,s(g^{-1}hg)\,a_g^{-1}.
\]
As duas classes de K permaneceram individualmente fixas.
A CI verificou a ação para todos os 24 elementos em cada caso.

Consequentemente, as duas classes encontradas na AH.794
permanecem distintas mesmo sob a ação de todo Aut(N) nos
modelos auxiliares estudados. Não há identificação adicional
entre elas por automorfismos externos ao núcleo K.

## Método

O verificador reconstrói as 512 seções, suas oito órbitas H e
as duas órbitas K. Para cada g∈S4, calcula a conjugação por um
levantamento explícito e pré-compõe a seção por a conjugação
interna h↦g⁻¹hg, preservando a projeção identidade no quociente.
A seção resultante é localizada entre as 512 enumeradas e
reduzida à sua classe K.

A escolha de levantamento não altera a classe K, pois dois
levantamentos do mesmo elemento de G diferem por K.
CI 53138208326: sucesso.

## Limites

O resultado vale para as apresentações auxiliares e para os
casos com G≅S4 enumerados. Não cobre M2/M3, k=1, cujo grupo
de imagem é D8 e exige uma enumeração própria de seções.
Não identifica M1–M3 com a colagem topológica original C15,
nem resolve Wh(C15) ou a cisão da extensão topológica original.

Verificador: verificadores/ah7795_c15_full_aut_action_on_s4_sections.py.
Workflow: .github/workflows/ah7795-c15-full-aut-action-s4-sections.yml.
