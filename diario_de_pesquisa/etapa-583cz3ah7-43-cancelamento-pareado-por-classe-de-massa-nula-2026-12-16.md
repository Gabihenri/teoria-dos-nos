# Etapa 583-CZ.3-AH.7.43 — cancelamento pareado por classe de massa nula

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 5.760 comparações racionais pareadas concluídas, 1.728 igualdades exatas certificadas, quatro testes sintéticos aprovados, CI verde e artefato conferido.

## Pergunta e método

A AH.7.42 certificou 54 produtos racionais unitários em {2,3}, no bloco de seis classes retiradas × nove classes inseridas. Esta etapa testou a causa algébrica direta: para a classe inserida a e cada E⊆Q\{a}, comparar exatamente:
\[
R(E)\stackrel{?}{=}R(E\cup\{a\}).
\]
As razões foram reconstruídas a partir das contagens inteiras e reduzidas como frações. Em cada sextuplo há 32 pares; os dois termos têm sinais opostos na sexta diferença.

## Suporte exato das nove classes

As nove classes do bloco unitário têm suporte matricial exatamente em uma única célula, sempre na palavra D8 `00101101` e na holonomia {1,4}. A massa em {2,3} é exatamente zero:

| Classe | Única célula positiva | Contagem | Massa {2,3} |
|---|---|---:|---:|
| P03 | `00101101` / {1,4} | 8 | 0 |
| P06 | `00101101` / {1,4} | 16 | 0 |
| P08 | `00101101` / {1,4} | 48 | 0 |
| P12 | `00101101` / {1,4} | 4 | 0 |
| P15 | `00101101` / {1,4} | 24 | 0 |
| P19 | `00101101` / {1,4} | 12 | 0 |
| P21 | `00101101` / {1,4} | 32 | 0 |
| P22 | `00101101` / {1,4} | 36 | 0 |
| P26 | `00101101` / {1,4} | 16 | 0 |

## Resultado das comparações pareadas

| Holonomia | Células | Pares testados | Razões iguais | Razões diferentes | Células com 32/32 igualdades |
|---|---:|---:|---:|---:|---:|
| {1,4} | 90 | 2.880 | 0 | 2.880 | 0 |
| {2,3} | 90 | 2.880 | **1.728** | 1.152 | **54** |

Em {2,3}, as nove classes com massa zero produzem 6 células cada; em todas as 54 células, as 32 comparações são iguais, totalizando 1.728 igualdades racionais exatas. Nas outras seis classes inseridas (P01, P09, P10, P17, P23 e P25), as 32 comparações diferem em cada uma das seis remoções, totalizando 1.152 desigualdades.

Em {1,4}, todas as nove classes têm massa positiva na única célula `00101101`. Mesmo que a palavra da testemunha seja `11111111`, a exclusão altera a massa total N(E); por isso, as razões R(E) e R(E∪{a}) diferem em todos os 2.880 pares.

## Demonstração do cancelamento

Quando a classe a tem massa zero em {2,3}, excluir a ou mantê-la no conjunto de classes não altera nenhuma das contagens marginais dessa holonomia. Assim, para todo E⊆Q\{a}:
\[
R(E)=R(E\cup\{a\}).
\]
Na diferença finita, os termos correspondentes têm sinais opostos:
\[
(-1)^{6-|E|}f(E)+(-1)^{6-(|E|+1)}f(E\cup\{a\})=0.
\]
As 32 duplas cancelam par a par, provando diretamente I6=0 e o produto racional unitário 1/1 da AH.7.42. A certificação não depende de uma coincidência entre os 64 fatores nem de tolerância numérica.

A identidade entre paridade de suporte e produto unitário foi verificada célula por célula: em {2,3}, as 54 células com produto unitário são exatamente as 54 células com 32/32 pares iguais; em {1,4}, nenhuma das 90 células apresenta esse padrão.

## Conclusão científica

**Conclusão AH.7.43:** a nulidade exata das 54 diferenças de sexta ordem em {2,3} decorre de uma propriedade estrutural simples e certificada: as nove classes inseridas têm massa rigorosamente zero nessa holonomia e suporte em uma única célula da outra holonomia, `00101101`/{1,4}. A função marginal é independente da inclusão/exclusão dessas classes em {2,3}; os 64 termos cancelam em 32 pares iguais com sinais opostos.

Em {1,4}, as mesmas classes têm massa positiva, alteram a massa total e todas as 2.880 comparações pareadas são desiguais. O contraste entre holonomias é, portanto, explicado pela diferença exata de suporte das classes, e não por erro numérico ou por uma interação topológica misteriosa.

A demonstração vale para a função marginal R definida no estudo, a palavra testemunha P13/`11111111` e a vizinhança rotulada 6×15. Não estabelece invariância por isotopia, causalidade topológica ou universalidade.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_43_pairwise_zero_mass_cancellation.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_43_pairwise_zero_mass_cancellation.py` — quatro controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-43.yml`.
- CI final: [49933789775 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49933789775).
- Commit da execução final: `ae95c54ed2627a6b0322f3ee7a8c93d05228a066`.
- Artefato: 17060203514, `borromean-stage583cz3ah7-43-pairwise-zero-mass-cancellation`.
- SHA-256 ZIP: `6cbcd6782ff43b936aee56c37a292d63ecb70d3b419ad65a438582cd1ffbfa5b`.
- SHA-256 JSON: `1d80e7a4bcdd8fff7ee10701dc2b2065bb6eeca4409e534d1ee0d1b83f0df278`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.
