# AH.7.829-C15 — distribuição das classes de reflexão nas seções D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53154957771, job 164602381651, etapa Verify D8 reflection-class distribution.

## Correção do produto

A relação D8 srs=r⁻¹, s²=1 implica (sr)²=1.
Logo o bloco livre correto é
\[
X=U_sU_r,
\]
e não U_sU_r⁻¹. O verificador usa agora o produto
correto; a versão inicial desta etapa, que usava a inversa,
fica substituída.

## Resultado

Nas 1024 seções da busca limitada |Uᵢⱼ|≤2, em cada
modelo M2/M3, k=1, a distribuição é:

| Classe Γ(2) de X=U_sU_r | M2 | M3 |
|---|---:|---:|
| X=I | 256 | 256 |
| X=−I | 256 | 256 |
| reflexão P mod 2 = [[1,1],[0,1]] | 256 | 256 |
| reflexão P mod 2 = [[1,1],[1,0]] | 256 | 256 |

As outras duas classes de reflexão não aparecem na janela
de busca examinada. Em ambos os modelos, as quatro classes
observadas têm multiplicidade uniforme 256, totalizando
1024 seções.

A classe AH.825 é a reflexão com rótulo
[[1,1],[0,1]]. A classe AH.802 é a reflexão com rótulo
[[1,1],[1,0]]. São distintas, em concordância com a AH.827
corrigida.

## Limites

A distribuição é exata para as 1024 seções encontradas
na janela |Uᵢⱼ|≤2, mas não classifica todas as seções
integrais. As duas classes de reflexão ausentes podem
conter seções fora da janela. Não identifica os modelos
auxiliares com C15 nem determina Wh(C15).
