# AH.7.650-C15 — estabilizador por isometrias do hipercubo para os gaps

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53080824514` — job `164369915239` concluído com sucesso.

## Objetivo

Enumerar todas as isometrias combinatórias do hipercubo adaptado, dadas por permutações das quatro coordenadas e reflexões coordenadas, e testar separadamente a preservação do conjunto dos 67 vértices comuns e da função assinada
\[
\Delta(v)=m_{\mathrm{trans}}(v)-m_{\mathrm{M3}}(v).
\]

## Método

Foram examinadas exatamente (4!\,2^4=384) transformações. Os vértices foram transportados para as coordenadas adaptadas por (P^{-1}), submetidos à permutação/reflexão de coordenadas e retornados pelas coordenadas de (P). A comparação foi feita com aritmética racional exata.

## Resultado certificado

| Teste | Número |
|---|---:|
| Isometrias examinadas | 384 |
| Vértices comuns | 67 |
| Transformações que preservam o conjunto | 1 |
| Transformações que preservam também Δ ponto a ponto | 1 |
| Preservam o conjunto, mas não Δ | 0 |

A única transformação estabilizadora é a identidade: permutação ((0,1,2,3)) e vetor de reflexões ((0,0,0,0)).

## Interpretação e limites

No grupo de 384 isometrias do hipercubo adaptado, o conjunto finito dos 67 vértices comuns tem estabilizador trivial. Consequentemente, a rotulagem por (Delta) não reduz ainda mais esse estabilizador: a única simetria que preserva o conjunto também preserva os gaps ponto a ponto.

**Conclusão demonstrada computacionalmente:** não há simetria não trivial do hipercubo adaptado que preserve o conjunto dos vértices comuns.

**Limite:** trata-se somente da ação das 384 isometrias combinatórias do domínio adaptado sobre o conjunto finito de vértices comuns e sua rotulagem. Não exclui outras simetrias afins nem implica conclusão sobre o poset completo, as colagens toroidais ou a topologia global.

## Reprodutibilidade

- Verificador: `verificadores/ah7650_c15_cube_symmetry_gap_data.py`
- Workflow: `.github/workflows/ah7650-c15-cube-symmetry-gap-data.yml`
- CI: `53080824514` — sucesso; saída `PASS`.
