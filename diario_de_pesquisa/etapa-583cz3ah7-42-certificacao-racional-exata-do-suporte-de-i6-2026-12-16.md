# Etapa 583-CZ.3-AH.7.42 — certificação racional exata do suporte de I6

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 180 produtos racionais exatos certificados, 64 razões por célula, reconciliação em 80 dígitos, cinco testes sintéticos aprovados e artefato conferido.

## Pergunta e identidade

A AH.7.41 encontrou 54 células em que I6 é numericamente nulo em {2,3}, mas não em {1,4}. Para distinguir identidade exata de arredondamento, foi calculado:
\[
\Pi_6(Q;c,w)=\prod_{E\subseteq Q}R(E)^{(-1)^{6-|E|}},
\qquad
I_6(Q;c,w)=\log_2\Pi_6(Q;c,w).
\]
Cada R(E) foi reconstruído como fração racional exata a partir das contagens inteiras:
\[
R(E)=\frac{n(E)N(E)}{n_w(E)n_c(E)}.
\]
O produto alternado foi reduzido por máximo divisor comum usando aritmética de frações; o logaritmo só foi aplicado depois da redução.

## Resultado exato nas 180 células

| Holonomia | Produto racional exatamente 1 | Produto racional diferente de 1 |
|---|---:|---:|
| {1,4} | **0/90** | 90/90 |
| {2,3} | **54/90** | 36/90 |

Em {2,3}, as 54 células anteriormente identificadas como nulas têm produto racional reduzido exatamente 1/1. Portanto, I6=log2(1)=0 é uma identidade exata, não um artefato de ponto flutuante nem um resíduo abaixo do limiar de 80 dígitos.

Em {1,4}, todos os 90 produtos são diferentes de 1; logo, todas as 90 diferenças são não nulas. As 36 células não nulas de {2,3} correspondem ao mesmo subconjunto de seis classes inseridas que também permanece não nulo em {1,4}.

## Estrutura combinatória das 54 identidades

As 54 identidades formam exatamente o bloco cartesiano:
- seis classes retiradas: P04, P05, P11, P18, P20 e P24;
- nove classes inseridas: P03, P06, P08, P12, P15, P19, P21, P22 e P26.

Cada uma das nove classes inseridas produz seis produtos unitários, um para cada classe retirada. Equivalentemente, cada classe retirada participa de nove identidades. O produto reduzido em todas essas células é 1/1.

As seis classes inseridas restantes — P01, P09, P10, P17, P23 e P25 — produzem produtos não unitários nas duas holonomias. Assim, o suporte exato de I6 em {2,3} é o bloco 6×6 dessas seis classes, enquanto em {1,4} o suporte abrange a grade 6×15 inteira.

## Reconciliação numérica independente

Para as 180 células, calculou-se log2(Π6) a partir do produto racional exato e comparou-se com o valor AH.7.37, obtido pela recomputação das marginais em precisão arbitrária.

- Erro máximo em {1,4}: 5,7391×10^-80 bit.
- Erro máximo em {2,3}: 8,1175×10^-80 bit.

Todos os casos ficaram abaixo da tolerância de 10^-70 bit. Os produtos não unitários também receberam certificados compactos: comprimento decimal dos numeradores/denominadores e SHA-256 dos inteiros reduzidos. Os maiores numeradores/denominadores têm 603 dígitos em {1,4} e 582 em {2,3}. Para os produtos unitários, o artefato guarda explicitamente numerador=1 e denominador=1.

## Conclusão científica

**Conclusão AH.7.42:** a diferença de suporte entre as holonomias foi certificada exatamente. Em {2,3}, as 54 células do bloco 6×9 têm produto racional alternado igual a 1, portanto I6=0 por identidade. Em {1,4}, nenhuma das 90 células tem produto unitário. A classificação não depende de tolerância numérica, arredondamento ou interpretação de resíduos próximos de zero.

O padrão exato está associado às nove classes de alta multiplicidade e baixa massa C8 por componente identificadas em AH.7.39, mas essa associação não prova causalidade. O resultado é uma identidade da função marginal para a partição rotulada, a palavra P13/`11111111` e a vizinhança de troca especificada; não é uma prova de invariância por isotopia ou universalidade.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_42_exact_rational_i6_support.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_42_exact_rational_i6_support.py` — cinco controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-42.yml`.
- CI: [49933117615 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49933117615).
- Commit da execução final: `8d7b7fcae9870a992ee301e43d30c84886709bee`.
- Artefato: 17061915727, `borromean-stage583cz3ah7-42-exact-rational-i6-support`.
- SHA-256 ZIP: `0966a4e3b67f74453217748130546976ce405168d588fbed7370200bcf20cb8c`.
- SHA-256 JSON: `b9b934ce307d775112d84e2071d09430ab4c1db162d0bc0245d63bbffdb54cd1`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.
