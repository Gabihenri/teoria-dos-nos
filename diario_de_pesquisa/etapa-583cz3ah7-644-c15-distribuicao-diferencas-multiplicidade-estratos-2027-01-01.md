# AH.7.644-C15 — distribuição exata das diferenças de multiplicidade por estrato de fronteira

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53078711365` — job `164363080994` concluído com sucesso.

## Objetivo

Refinar a tabela cruzada de AH.643, calculando a diferença assinada e absoluta entre as multiplicidades de incidência do scaffold transportado e do scaffold padrão M3, estratificada pelo número de faces da fronteira incidentes em cada vértice comum.

## Método

O verificador `verificadores/ah7644_c15_multiplicity_gap_by_boundary.py` reutiliza as enumerações exatas de AH.640 e calcula, para cada um dos 67 vértices comuns, o número de faces de fronteira incidentes e a diferença
\[
\Delta(v)=m_{\mathrm{trans}}(v)-m_{\mathrm{M3}}(v).
\]
A CI também confere os totais por estrato e a reconciliação com AH.642–AH.643.

## Distribuição assinada

| Faces de fronteira | \(\Delta\) | Quantidade |
|---:|---:|---:|
| 0 | +2 | 1 |
| 0 | +3 | 2 |
| 1 | +1 | 3 |
| 1 | +2 | 5 |
| 1 | +3 | 4 |
| 2 | 0 | 2 |
| 2 | +1 | 6 |
| 2 | +2 | 11 |
| 2 | +3 | 6 |
| 3 | −1 | 1 |
| 3 | 0 | 3 |
| 3 | +1 | 6 |
| 3 | +2 | 7 |
| 3 | +3 | 3 |
| 4 | 0 | 4 |
| 4 | +1 | 2 |
| 4 | +2 | 1 |

## Síntese

Entre os 67 vértices comuns:
- 57 têm multiplicidade maior no scaffold transportado;
- 9 têm multiplicidades iguais;
- 1 tem multiplicidade menor no scaffold transportado.

**Correção posterior por AH.648:** os valores assinados por estrato foram recomputados independentemente. A distribuição absoluta correta é 0 em 9 casos, 1 em 18 casos (17 com Δ=+1 e um com Δ=−1), 2 em 25 casos e 3 em 15 casos. Portanto, a contagem anterior de 17 casos com |Δ|=1 e 16 com |Δ|=3 estava incorreta. O maior desvio observado continua sendo 3. Os totais por estrato permanecem 3, 12, 25, 20 e 7, respectivamente.

## Interpretação e limites

**Conclusão demonstrada computacionalmente:** a distribuição assinada e a distribuição absoluta foram calculadas com aritmética racional exata e reconciliam os 67 vértices comuns e as contagens anteriores.

A assimetria observada — 57 diferenças positivas contra uma negativa — é uma propriedade desta comparação finita específica. Não é um invariante topológico estabelecido e não permite inferir equivalência ou não equivalência global, nem reconstruir o poset completo de faces.

## Reprodutibilidade

- Verificador: `verificadores/ah7644_c15_multiplicity_gap_by_boundary.py`
- Workflow: `.github/workflows/ah7644-c15-multiplicity-gap-by-boundary.yml`
- CI: `53078711365` — sucesso.
