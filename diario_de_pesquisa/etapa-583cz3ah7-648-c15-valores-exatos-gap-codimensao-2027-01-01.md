# AH.7.648-C15 — valores exatos do gap por codimensão de fronteira

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53080010663` — job `164367266771` concluído com sucesso.

## Objetivo

Refinar AH.647 substituindo a classificação apenas pelo sinal por histogramas dos valores inteiros exatos de
\[
\Delta(v)=m_{\mathrm{trans}}(v)-m_{\mathrm{M3}}(v),
\]
separados pela codimensão de fronteira do vértice no domínio adaptado.

## Resultado

| Codimensão | Histograma exato de Δ | Vértices |
|---:|---|---:|
| 0 | {2: 1, 3: 2} | 3 |
| 1 | {1: 3, 2: 5, 3: 4} | 12 |
| 2 | {0: 2, 1: 6, 2: 11, 3: 6} | 25 |
| 3 | {-1: 1, 0: 3, 1: 6, 2: 7, 3: 3} | 20 |
| 4 | {0: 4, 1: 2, 2: 1} | 7 |

A soma global dos valores assinados fornece:
- Δ = -1: 1 vértice;
- Δ = 0: 9 vértices;
- Δ = 1: 17 vértices;
- Δ = 2: 25 vértices;
- Δ = 3: 15 vértices.

Logo, há 57 gaps positivos, 9 nulos e 1 negativo, em 67 vértices. A soma dos histogramas por codimensão reconcilia exatamente AH.646 e AH.647.

## Correção de consistência em relação a AH.644

O histograma absoluto resumido anteriormente em AH.644 (0:9, 1:17, 2:25, 3:16) não é compatível com os valores assinados exatos agora verificados. A recomputação de AH.648 implica o histograma absoluto correto:
- |Δ| = 0: 9;
- |Δ| = 1: 18 (17 positivos e 1 negativo);
- |Δ| = 2: 25;
- |Δ| = 3: 15.

Assim, a contagem anterior de |Δ|=1 e |Δ|=3 em AH.644 deve ser considerada corrigida por AH.648. Os totais de sinal de AH.644 (57 positivos, 9 nulos e 1 negativo) permanecem consistentes.

## Interpretação e limites

Os gaps positivos de magnitude 3 aparecem nas codimensões 0, 1, 2 e 3; não aparecem na codimensão 4. O único gap negativo, de valor -1, está na codimensão 3. Os vértices com gap nulo concentram-se nas codimensões 2, 3 e 4.

**Conclusão demonstrada computacionalmente:** os histogramas assinados exatos por codimensão foram verificados e reconciliam os 67 vértices da partição anterior.

**Limite:** o resultado se refere somente aos vértices comuns de posto quatro e aos scaffolds finitos recortados no domínio adaptado. Não determina o poset completo, as colagens toroidais nem equivalência ou não-equivalência topológica global.

## Reprodutibilidade

- Verificador: `verificadores/ah7648_c15_gap_values_by_boundary_codimension.py`
- Workflow: `.github/workflows/ah7648-c15-gap-values-by-boundary-codimension.yml`
- CI: `53080010663` — sucesso.
