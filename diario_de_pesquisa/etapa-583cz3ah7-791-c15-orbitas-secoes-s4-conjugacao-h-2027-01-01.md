# AH.7.791-C15 — órbitas de seções de S4 por conjugação de H

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53136421356, job verify, etapa Verify H-conjugacy orbits of S4 sections.

## Resultado

A AH.790 fornece 512 seções da apresentação de Coxeter de S4
em cada modelo e valor de k testado. A ação simultânea do grupo
H=Hom(V,T)≅C2^6 por conjugação particiona essas 512 seções em
exatamente oito órbitas, todas de tamanho 64.

Consequentemente, a ação de H é livre em cada seção (estabilizador
trivial) e transitiva em cada uma das oito classes. O quociente do
conjunto de seções por conjugação de H tem cardinalidade 8.

O mesmo histograma ocorre nos 21 casos:
- M1, k=1,…,8;
- M2, k=2,…,8;
- M3, k=2,…,8.

## Método

Para cada tripla (L1,L2,L3) e cada twist κ∈H, calculamos
(κL1κ⁻¹, κL2κ⁻¹, κL3κ⁻¹). As triplas foram codificadas pelas
imagens nos sete geradores da apresentação integral. O verificador
confirma que cada conjugada pertence ao conjunto das 512 seções,
calcula as órbitas e verifica que as oito órbitas são disjuntas
e cobrem o conjunto.

## Limites

A classificação é somente sob H. O núcleo integral completo
também contém C0, infinito; não foi classificada a ação de C0,
nem a conjugação por todo Aut(N_v). Portanto, as oito órbitas
não são necessariamente as classes de conjugação integrais
completas das seções.

O resultado é restrito aos modelos auxiliares codificados e aos
valores de k enumerados. Não identifica M1–M3 com a colagem
topológica original C15. Wh(C15) permanece em aberto.

Verificador: verificadores/ah7791_c15_s4_sections_h_conjugacy.py.
Workflow: .github/workflows/ah7791-c15-s4-sections-h-conjugacy.yml.
