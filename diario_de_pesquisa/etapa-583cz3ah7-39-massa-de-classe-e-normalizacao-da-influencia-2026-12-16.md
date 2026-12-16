# Etapa 583-CZ.3-AH.7.39 — massa de classe e normalização da influência local

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 15 classes e sete estratos de multiplicidade reconciliados, normalizações em 80 dígitos, cinco testes sintéticos aprovados, CI verde e artefato conferido por SHA-256.

## Pergunta e método

A AH.7.38 comparou a influência de inserção com C8_total por componente e encontrou associações fortes. Como as classes têm multiplicidades muito diferentes, esta etapa separou o tamanho de um componente da massa total da classe:
\[
C8_{\mathrm{classe}}=m\,C8_{\mathrm{componente}},
\qquad
M_{h,\mathrm{classe}}=m\,M_{h,\mathrm{componente}}.
\]
As médias e máximos de |I6| da AH.7.37 foram normalizados por C8 por componente, C8 total da classe e massa total da classe em cada holonomia. As razões foram calculadas em precisão arbitrária de 80 dígitos. Efeitos abaixo de 10^-70 foram marcados como numericamente nulos. AH.7.37 e AH.7.38 foram verificadas por hash e os efeitos médios foram reconciliados.

## Estratos de multiplicidade

As 15 classes inseríveis se distribuem em sete estratos:

| Multiplicidade | Classes | Número de perfis | Média bruta de |I6| — {1,4} | Média bruta de |I6| — {2,3} |
|---:|---|---:|---:|---:|
| 35 | P01, P09, P10, P17, P25 | 5 | 0,005932783 | 0,006087670 |
| 45 | P23 | 1 | 0,000416045 | 0,000524183 |
| 1.365 | P22 | 1 | 0,0000000436 | numericamente nulo |
| 1.505 | P06, P12 | 2 | 0,0000000134 | numericamente nulo |
| 2.485 | P08, P21, P26 | 3 | 0,0000000706 | numericamente nulo |
| 2.870 | P15, P19 | 2 | 0,0000000459 | numericamente nulo |
| 3.010 | P03 | 1 | 0,0000000214 | numericamente nulo |

O estrato de multiplicidade 35 reúne a maior parte da massa C8 total entre as classes inseríveis: 10.154.293.100. Ele também contém as cinco maiores influências brutas. Em {2,3}, os demais estratos apresentam resíduos da escala de 10^-80, compatíveis com o limite da acumulação em 80 dígitos; não devem ser interpretados como efeitos reais distintos de zero.

## Comparação dentro do estrato de multiplicidade 35

O grupo P01, P09, P10, P17 e P25 permite comparação com multiplicidade fixa. Em ambas as holonomias, a ordenação de C8 por componente coincide perfeitamente com a ordenação da influência média:

- Pearson: 0,989 em {1,4}; 0,984 em {2,3}.
- Spearman: 1,000 nas duas holonomias.

Com apenas cinco classes, isso é uma regularidade descritiva interna, não uma inferência estatística. Ainda assim, é mais informativo que a correlação global entre 15 perfis, pois mantém a multiplicidade constante.

P25 e P17 continuam em primeiro e segundo lugares na influência bruta. A ordem persiste quando se normaliza pela massa total da classe em {1,4} e também pela massa da holonomia {2,3}. A normalização apenas por C8_total de classe, entretanto, altera a posição de P17: em {1,4}, P25 e P17 ficam nas posições 10 e 11; em {2,3}, P25 fica em primeiro e P17 em sexto. A normalização por C8 por componente produz a mesma instabilidade de ordem em alguns estratos.

Isso mostra que o denominador escolhido importa. A influência por massa total da classe preserva melhor a hierarquia P25/P17 do que a razão por C8 por componente isoladamente. As razões por C8 muito pequeno podem crescer artificialmente e precisam ser lidas com cautela.

## Resultados de P25 e P17

| Indicador | P25 | P17 |
|---|---:|---:|
| Multiplicidade | 35 | 35 |
| C8 por componente | 152.886.472 | 96.078.570 |
| C8 total da classe | 5.351.026.520 | 3.362.749.950 |
| Massa total da classe — {1,4} | 13.412.429.240 | 8.463.176.120 |
| Massa total da classe — {2,3} | 7.991.676.840 | 4.987.823.680 |
| Média bruta |I6| — {1,4} | 0,018112130 | 0,008603236 |
| Média bruta |I6| — {2,3} | 0,018436468 | 0,008279793 |

P25 mantém a primeira posição em todas as normalizações por massa total de classe examinadas. P17 é segundo na influência bruta e nas normalizações por massa total de classe de {2,3}; sua posição cai quando o denominador é C8_total isolado. A diferença não é um detalhe numérico: ela evidencia que influência bruta, influência por componente e influência por massa total são medidas distintas.

## Associações globais

A correlação entre a influência bruta média e a massa total de C8 da classe é elevada:

| Descritor | {1,4}: Pearson | {1,4}: Spearman | {2,3}: Pearson | {2,3}: Spearman |
|---|---:|---:|---:|---:|
| C8 total da classe | 0,991 | 1,000 | 0,989 | 0,759 |
| C8 por componente | 0,991 | 0,979 | 0,989 | 0,712 |
| Massa total da classe — {1,4} | 0,991 | 1,000 | 0,989 | 0,759 |
| Massa total da classe — {2,3} | 0,991 | 0,887 | 0,989 | 0,889 |
| Multiplicidade | -0,471 | -0,751 | -0,481 | -0,733 |

Essas associações são fortemente influenciadas pela separação entre o estrato de multiplicidade 35 e os estratos de multiplicidade muito maior, mas de massa C8 extremamente pequena. Não constituem prova de que massa de classe cause o efeito. A comparação dentro do estrato 35 é mais controlada, mas ainda contém somente cinco perfis.

## Conclusão científica

**Conclusão AH.7.39:** a hierarquia de influência local é fortemente associada à massa total C8 da classe e, dentro do estrato de multiplicidade 35, a ordenação de C8 por componente coincide com a ordenação do efeito em ambas as holonomias. P25 permanece a classe mais influente após normalização por massa total; P17 permanece em segundo em várias normalizações de massa, mas perde posições quando o denominador é C8 por componente ou C8 total isolado.

Portanto, não existe uma única normalização neutra: a escolha da escala muda a ordenação, sobretudo para classes de massa muito pequena. A etapa separa explicitamente efeito bruto, efeito por componente e efeito por massa total, sem privilegiar uma razão como causal ou universal.

Os resultados são descritivos do conjunto de 15 perfis inseríveis na vizinhança de Q*. Não demonstram causalidade, significância estatística, independência, invariância por isotopia ou universalidade.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_39_class_mass_normalization.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_39_class_mass_normalization.py` — cinco controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-39.yml`.
- CI: [49931532029 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49931532029).
- Commit da execução final: `04c2b4b8b0c0f4960a7056d4a22eca09516daab5`.
- Artefato: 17060581910, `borromean-stage583cz3ah7-39-class-mass-normalization`.
- SHA-256 ZIP: `f261269d4937d069e37979546733ef5a3ca2d13c494f7194efb2966a4fa682dd`.
- SHA-256 JSON: `dd4b3d6cfa5354493bab161653d719d6d936fd48742f91df4f8ba2527d75fe4d`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.
