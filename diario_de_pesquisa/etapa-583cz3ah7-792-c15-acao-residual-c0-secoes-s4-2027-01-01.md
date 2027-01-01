# AH.7.792-C15 — ação residual amostrada de C0 sobre as classes de seções

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53137238678, job verify, etapa Verify residual C0 action on section orbits.

## Questão

AH.791 classificou 512 seções de S4 em oito órbitas sob
H=Hom(V,T)≅C2^6. O núcleo integral é K≅H×C0.
Nesta etapa calculamos a conjugação por representantes integrais
de C0 sobre essas oito classes, distinguindo o quociente
C0/Gamma(2) da parte congruencial infinita.

## Resultado verificado

Nos casos com dim(W)=1, foram amostrados 144 elementos integrais
de C0 por modelo/valor de k, cobrindo os oito resíduos (U mod 2,F).
Para cada resíduo, todos os representantes integrais testados
induziram a mesma permutação das oito órbitas de H. No conjunto
amostrado apareceram exatamente quatro permutações, formando
um grupo V4≅C2×C2; dois dos oito resíduos atuaram trivialmente.
O padrão ocorreu em M1, k=1,…,8 e M2/M3, k=2,…,8.

Nos casos dim(W)=2, C0/Gamma(2) é trivial pelo resultado AH.761;
esta etapa não classifica a ação da própria Gamma(2).

## Método

Para cada representante integral U∈GL(2,Z) no intervalo de
coeficientes [-2,2] e cada F admissível, construímos o levantamento
central C por x_i↦x_i z_i(C), com z_i(C)=(C(q_i)-q_i)/2.
Calculamos C L C⁻¹ para cada gerador de Coxeter de cada uma das
oito classes de seções de H. A ação foi então reduzida ao índice
da órbita H da seção conjugada.

A CI 53137238678 verificou as 21 instâncias, as 144 escolhas
integrais em cada caso de posto um, a independência do representante
integral entre os elementos amostrados de cada resíduo, e a imagem
permutacional V4.

## Limites essenciais

A AH.793 fechou a lacuna relativa à ação no conjunto das oito órbitas: os geradores padrão de Gamma(2) atuam trivialmente, de modo que a ação fatora por C0/Gamma(2). Combinando esse fato com os oito resíduos testados, a imagem nesse conjunto é V4 e o núcleo residual tem ordem 2. A amostragem de U em [-2,2] não substitui a prova da ação de Gamma(2); essa prova foi feita separadamente na AH.793.

Também não se classificou a conjugação por todo o núcleo K ou
por todo Aut(N_v), e não se identificou M1–M3 com a colagem
topológica original C15. Wh(C15) permanece em aberto.

Verificador: verificadores/ah7792_c15_residual_c0_action_on_sections.py.
Workflow: .github/workflows/ah7792-c15-residual-c0-action-on-sections.yml.
