# AH.7.645-C15 — perfis assinados de diferença de multiplicidade em cada face adaptada

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53078963918` — job `164363884335` concluído com sucesso.

## Objetivo

Refinar AH.644 ao decompor, para cada uma das oito faces do domínio adaptado (P([0,1]^4)), os vértices comuns segundo o sinal da diferença entre as multiplicidades de incidência do scaffold transportado e do scaffold padrão M3.

## Método

Para cada vértice comum (v), calcula-se
\[
\Delta(v)=m_{\mathrm{trans}}(v)-m_{\mathrm{M3}}(v).
\]
O vértice é contado na face (z_i=0) ou (z_i=1) quando a coordenada adaptada correspondente satisfaz essa igualdade. A contagem é feita separadamente em cada face; vértices em interseções de faces aparecem em mais de um perfil.

## Resultado

| Face | \(\Delta>0\) | \(\Delta=0\) | \(\Delta<0\) | Vértices incidentes |
|---|---:|---:|---:|---:|
| \(z_0=0\) | 25 | 9 | 1 | 35 |
| \(z_0=1\) | 4 | 0 | 0 | 4 |
| \(z_1=0\) | 25 | 1 | 0 | 26 |
| \(z_1=1\) | 9 | 4 | 1 | 14 |
| \(z_2=0\) | 24 | 5 | 0 | 29 |
| \(z_2=1\) | 9 | 2 | 0 | 11 |
| \(z_3=0\) | 11 | 3 | 0 | 14 |
| \(z_3=1\) | 11 | 5 | 1 | 17 |

## Interpretação e limites

Todos os oito perfis têm pelo menos um vértice com diferença positiva. A única diferença negativa observada globalmente aparece nas faces (z_0=0), (z_1=1) e (z_3=1), pois o mesmo vértice pode pertencer à interseção dessas faces; não são três vértices negativos distintos. A face (z_0=1) não contém vértices com multiplicidades iguais ou com diferença negativa.

As contagens por face não são disjuntas e não devem ser somadas para recuperar o total global. O conjunto global continua sendo o de AH.644: 57 diferenças positivas, 9 nulas e 1 negativa entre 67 vértices comuns.

**Conclusão demonstrada computacionalmente:** os oito perfis por face foram calculados exatamente e cada perfil foi validado pela CI.

**Limite:** os dados descrevem somente os vértices comuns de posto quatro e as oito faces do domínio adaptado. Não determinam o poset completo, as colagens globais ou equivalência topológica.

## Reprodutibilidade

- Verificador: `verificadores/ah7645_c15_multiplicity_gap_by_facet.py`
- Workflow: `.github/workflows/ah7645-c15-multiplicity-gap-by-facet.yml`
- CI: `53078963918` — sucesso.
