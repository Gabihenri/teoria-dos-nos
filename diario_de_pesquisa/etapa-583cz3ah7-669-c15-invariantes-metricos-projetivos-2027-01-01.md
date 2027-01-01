# AH.7.669-C15 — distinção entre invariantes métricos e projetivos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**CI:** `53088072965` — sucesso.  
**Verificador:** `verificadores/ah7669_c15_metric_projective_invariants.py`.

## Objetivo

Determinar se a separação direcional observada em AH.668 também preserva a medida angular euclidiana entre as direções normais das duas famílias.

## Resultados

A configuração inicial apresenta ângulo mínimo euclidiano entre direções normais de **0,364789907288 rad** (aproximadamente 20,90°).

Foram aplicados seis cisalhamentos racionais não ortogonais. Os ângulos mínimos resultantes foram:

| Cisalhamento | Ângulo mínimo (rad) |
|---|---:|
| E(0,1), k=1 | 0,201357920790 |
| E(1,2), k=2 | 0,612554738339 |
| E(2,3), k=3 | 0,333473172252 |
| E(3,0), k=-2 | 0,254371734662 |
| E(0,2), k=3 | 0,137983499344 |
| E(1,3), k=-1 | 0,481275373942 |

Em todos os seis casos, os cálculos racionais exatos confirmaram a preservação das cardinalidades 5 e 2 e a disjunção das direções projetivas. A medida angular, calculada numericamente a partir dos normais racionais transformados, variou.

## Interpretação

- **Projetivo:** a identidade de direções e a disjunção entre as duas famílias são preservadas pela transformação linear invertível comum.
- **Afim:** incidência, alinhamento e relações de paralelismo são preservados por transformações afins invertíveis; o recorte e as posições relativas ao domínio devem ser tratados com a transformação correspondente do domínio.
- **Métrico euclidiano:** ângulos e comprimentos não são, em geral, preservados por cisalhamentos. A invariância métrica é esperada sob isometrias, não sob (GL(4,\mathbb Q)) arbitrário.

## Limites

A auditoria angular é numérica, embora os vetores normais transformados e a disjunção direcional sejam tratados exatamente como racionais. O conjunto de seis cisalhamentos é finito e não representa todas as transformações afins. O teste não afirma mudança da topologia dos arranjos nem equivalência topológica.

**Conclusão:** AH.669-C15 homologada. A separação direcional é projetiva, enquanto a menor distância angular euclidiana entre direções não é um invariante geral sob cisalhamentos.
