# AH.7.791-C15 — órbitas de seções de S4 por conjugação de H

**Data:** 2027-01-01  
**Estado:** verificador e CI criados; homologação pendente.

## Pergunta

A AH.790 construiu 512 seções da apresentação de Coxeter de S4
em cada modelo auxiliar e valor de k testado. Nesta etapa,
classificamos essas seções sob conjugação simultânea pelo subgrupo
finito H=Hom(V,T)≅C2^6 do núcleo.

## Método

Para cada uma das 512 triplas (L1,L2,L3), e para cada um dos
64 twists κ∈H, calculamos
(κL1κ⁻¹, κL2κ⁻¹, κL3κ⁻¹).
As triplas são codificadas por suas imagens nos sete geradores
da apresentação integral. O verificador exige que cada conjugada
volte ao conjunto de 512 seções, e calcula as órbitas e o
histograma dos tamanhos.

A auditoria cobre M1, k=1,…,8 e M2/M3, k=2,…,8.

## Limites

A ação considerada é apenas a conjugação pelo subgrupo H. Não
classifica órbitas sob o núcleo integral completo K, que também
contém C0, nem sob todo Aut(N_v). Não identifica os modelos
auxiliares com a colagem topológica original C15. A classe
Wh(C15) permanece em aberto.

