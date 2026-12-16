# Etapa 583-CZ.3-AH.7.28 — influência por exclusão de uma classe e estabilidade da concentração D8

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — censo integral, 44 cenários de exclusão (22 classes × duas holonomias), cinco testes sintéticos aprovados, CI concluída com sucesso e artefato verificado.

## Pergunta

A concentração de \`11111111\` próxima de \(R=1\) é distribuída entre várias classes ou depende de poucas classes? A retirada de uma classe modifica a conclusão quando todas as marginais globais são recalculadas?

A AH.7.28 executa uma análise de influência leave-one-exact-class-out. Em cada cenário, remove uma classe exata inteira e sua multiplicidade, subtrai sua matriz C8 ponderada do total \(N_h\) e de cada marginal \(n_{wh}\), e recalcula \(R_{wch}\) para todas as classes restantes e todas as 30 palavras. Assim, a análise não congela denominadores nem confunde a retirada de observações com a retirada de seus efeitos marginais.

## Método

Para cada classe remanescente \(c\), palavra \(w\) e holonomia \(h\):
\[
R_{wch}^{(-q)}=
\frac{n_{wch}N_h^{(-q)}}{n_{wh}^{(-q)}n_{ch}},
\qquad
d_{wch}^{(-q)}=|\log_2R_{wch}^{(-q)}|.
\]
O sobrescrito \((-q)\) indica a exclusão integral da classe \(q\). O critério de proximidade permanece \(d\le0,10\) bits.

Em cada cenário, foram recalculados:
1. contagens ponderadas pela multiplicidade dos componentes;
2. contagens com um voto por classe exata;
3. participação de \`11111111\` no total de células próximas;
4. ranking da palavra-alvo entre as 30 palavras D8.

Foram excluídas uma a uma as 22 classes positivas C8, que representam 20.909 componentes. O procedimento foi aplicado separadamente às holonomias \(\{1,4\}\) e \(\{2,3\}\).

## Resultado global de estabilidade

| Indicador | \(\{1,4\}\) | \(\{2,3\}\) |
|---|---:|---:|
| Participação ponderada inicial de \`11111111\` | 84,44% | 75,00% |
| Participação inicial após deduplicar classes | 36,36% | 75,00% |
| Faixa da participação ponderada nas 22 exclusões | 6,82%–95,97% | 60,00%–100,00% |
| Faixa da participação deduplicada | 25,00%–77,78% | 60,00%–100,00% |
| Ranking deduplicado em todas as exclusões | 1º | 1º |
| Ranking ponderado em todas as exclusões | Não | Sim |
| Exclusões em que a palavra-alvo deixa de ser 1ª no ranking ponderado | 1 | 0 |
| Exclusões em que a palavra-alvo deixa de ter células próximas | 0 | 0 |

**Resultado robusto:** em ambas as holonomias, \`11111111\` permanece em primeiro lugar em todos os 22 cenários quando cada classe recebe um único voto. Na contagem ponderada, permanece em primeiro lugar em todas as exclusões, exceto uma: retirar P25 na holonomia \(\{1,4\}\).

Logo, o destaque da palavra não depende exclusivamente de uma única classe, mas a magnitude da sua participação ponderada é sensível à composição do censo.

## Experimento crítico: retirar P25 em \(\{1,4\}\)

No censo original, a palavra-alvo tem 38 células próximas entre 45, ou 84,44%. A classe P25, de multiplicidade 35, fornece 35 dessas 38 células.

Ao retirar P25 e recalcular todas as marginais:
- \`11111111\` passa a ter três células próximas, nas classes P04, P20 e P24;
- sua participação ponderada cai para 3/44 = 6,82%;
- seu ranking ponderado cai para 2º;
- no censo deduplicado, conserva três classes próximas e permanece em 1º, com 3/10 = 30%.

A palavra \`01101111\` passa a ter 36 células ponderadas próximas, contra três da palavra-alvo. Esse novo conjunto é composto por:
- P11, multiplicidade 35, com \(R=0,9358561\) e distância \(0,0956414\) bits;
- P20, singleton, com \(R=1,0524648\) e distância \(0,0737720\) bits.

A retirada de P25 desloca as marginais globais o suficiente para que a célula de P11 para \`01101111\`, antes fora do limiar, entre na faixa de 0,10 bits. A multiplicidade de P11 então transforma um único par classe–palavra em 35 células de componentes. Esse é o mecanismo aritmético da troca no ranking ponderado.

Para a palavra-alvo, após retirar P25:
| Classe | \(R^{(-P25)}\) | Distância (bits) |
|---|---:|---:|
| P04 | 1,053560 | 0,075272 |
| P20 | 1,043218 | 0,061041 |
| P24 | 1,033263 | 0,047208 |

A concentração de \`11111111\` não desaparece; o que muda é a concorrência relativa quando as marginais são atualizadas.

## Exclusões de P24, P20 e P04

Na holonomia \(\{1,4\}\), retirar isoladamente P24, P20 ou P04 mantém a palavra-alvo em primeiro lugar nos dois rankings. A participação ponderada passa, respectivamente, a 33,33%, 40,00% e 25,00%. A redução reflete a retirada de uma das próprias classes próximas da palavra-alvo, combinada à atualização dos denominadores.

Na holonomia \(\{2,3\}\), a palavra-alvo permanece em primeiro lugar em todas as exclusões. Ao retirar P24 ou P20, as duas classes próximas remanescentes são P04 e a outra singleton, e todas as células positivas próximas pertencem à palavra-alvo. As participações ficam em 100%. Retirar P04 deixa duas células-alvo em três células próximas, ou 66,67%.

## Influência de outras classes e assimetria entre holonomias

Na holonomia \(\{1,4\}\), além de P25, retirar P04, P24 ou P20 reduz a participação ponderada da palavra-alvo para 25%, 33,33% e 40%. Já a retirada de P01 eleva a participação para 95,97%. Isso confirma que a proporção é uma propriedade do conjunto inteiro de marginais, e não uma soma fixa de contribuições locais.

Na holonomia \(\{2,3\}\), os efeitos mais fortes são diferentes: retirar P13, P20 ou P24 eleva a participação da palavra-alvo a 100%; retirar P18 ou P25 a reduz a 60%. Ainda assim, o ranking da palavra-alvo não muda.

A assimetria entre holonomias é relevante: a sensibilidade ponderada de \(\{1,4\}\) é muito maior, enquanto \(\{2,3\}\) conserva o primeiro lugar da palavra-alvo em todas as exclusões e mantém sua participação acima de 60%.

## Conclusão

**Conclusão AH.7.28:** a concentração de \`11111111\` não é um artefato exclusivo de P25. O padrão sobrevive à exclusão individual de qualquer classe quando cada classe exata recebe um único voto; a palavra-alvo permanece em primeiro lugar em todas as 44 comparações de ranking deduplicado.

Porém, na holonomia \(\{1,4\}\), a posição ponderada depende de P25: ao removê-la, \`01101111\` assume o primeiro lugar ponderado por causa de P11, classe de multiplicidade 35, que passa a satisfazer o critério após a recomputação das marginais. Portanto, a concentração é **estável no nível das classes, mas não inteiramente estável no nível dos componentes ponderados**.

Na holonomia \(\{2,3\}\), a estabilidade é mais forte: \`11111111\` permanece em primeiro lugar nos rankings ponderado e deduplicado em todas as exclusões.

A análise leave-one-class-out é um teste de sensibilidade descritivo sobre uma partição finita. Não é jackknife inferencial de uma amostra aleatória, não produz intervalo de confiança nem demonstra significância, causalidade, invariância por isotopia ou universalidade.

## Implementação e homologação

- Script: \`scripts/analyze_stage583cz3ah7_28_leave_one_class_out.py\`.
- Testes: \`scripts/tests/test_stage583cz3ah7_28_leave_one_class_out.py\` — cinco controles sintéticos aprovados.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-28.yml\`.
- CI: [49920653323 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49920653323).
- Artefato: 17055267921, \`borromean-stage583cz3ah7-28-leave-one-class-out\`.
- SHA-256 ZIP: \`bb438b049376c3bf882337e78dc660ed0fe54abf63b8e80e63aa1a9ef8a65598\`.
- SHA-256 JSON: \`808f3e960cd866d11d63aa9aeef903b3c7e182ee6f03c984b31b7dd9e8bb19fe\`.
