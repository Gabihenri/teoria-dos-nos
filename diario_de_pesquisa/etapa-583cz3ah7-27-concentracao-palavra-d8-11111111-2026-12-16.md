# Etapa 583-CZ.3-AH.7.27 — concentração da palavra D8 11111111 e controle de multiplicidade

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — censo integral reproduzido, cinco testes sintéticos aprovados, CI concluída com sucesso e artefato verificado.

## Pergunta

A palavra D8 \`11111111\` concentra as razões de enriquecimento próximas da fronteira \(R=1\)? Essa concentração permanece quando cada classe exata recebe um único voto, sem ponderação pela multiplicidade dos componentes?

A AH.7.26 encontrou 38 das 45 células positivas a até 0,10 bits da fronteira na holonomia \(\{1,4\}\) associadas à palavra \`11111111\`. A AH.7.27 reconstituiu o censo a partir das matrizes C8, usando a partição de classes exatas validada em AH.7.16/AH.7.17, e comparou:
1. contagem ponderada por componente;
2. contagem deduplicada, com um voto por classe exata;
3. decomposição aritmética de \(R\) em marginais.

## Método

Para cada classe \(c\), palavra \(w\) e holonomia \(h\):
\[
R_{wch}=\frac{n_{wch}N_h}{n_{wh}n_{ch}}
=\frac{P(W=w\mid C=c,H=h)}{P(W=w\mid H=h)}.
\]
A distância à fronteira é \(|\log_2 R|\). Logo, \(R>1\) significa que a palavra ocupa uma proporção maior dentro da classe do que no conjunto global daquela holonomia.

A invariância de matrizes C8 dentro de cada classe exata, certificada em AH.7.17, permite que cada classe tenha um único valor de \(R\); a multiplicidade apenas repete esse valor no censo ponderado por componente. Foram analisados 20.909 componentes com \(C8>0\), agrupados em 22 classes positivas, e 30 palavras D8.

## Resultado principal: a concentração persiste, mas é amplificada pela multiplicidade

| Medida em \(|\log_2 R|\le0,10\) | \(\{1,4\}\) | \(\{2,3\}\) |
|---|---:|---:|
| Células componente–palavra para \`11111111\` | 38 | 3 |
| Total de células próximas, todas as palavras | 45 | 4 |
| Fração ponderada da palavra-alvo | 84,44% | 75,00% |
| Pares classe–palavra para \`11111111\` | 4 | 3 |
| Total de pares classe–palavra próximos | 11 | 4 |
| Fração após deduplicar classes | 36,36% | 75,00% |
| Posição da palavra entre as 30, por contagem | 1ª | 1ª |

A concentração não é um artefato integral da multiplicidade: \`11111111\` continua sendo a palavra com mais classes próximas do limiar nas duas holonomias. Porém, na holonomia \(\{1,4\}\), a multiplicidade transforma quatro pares classe–palavra em 38 células de componentes. A fração de 84,44% cai para 36,36% quando cada classe recebe um único voto.

Na holonomia \(\{2,3\}\), a contagem ponderada e a deduplicada coincidem nesse limiar: três classes singleton da palavra-alvo respondem por três dos quatro pares próximos.

## Quais classes produzem o resultado?

A palavra \`11111111\` tem razão positiva em oito das 22 classes positivas de C8: quatro singleton e quatro classes repetidas de multiplicidade 35. Uma classe singleton adicional, P13, tem \(R<1\); as outras 14 classes têm \(R=0\) nesse cruzamento.

| Classe | Multiplicidade | \(R_{\{1,4\}}\) | Distância (bits) | \(R_{\{2,3\}}\) | Distância (bits) |
|---|---:|---:|---:|---:|---:|
| P24 | 1 | 1,030667 | 0,043578 | 1,026953 | 0,038370 |
| P20 | 1 | 1,040597 | 0,057412 | 1,038517 | 0,054525 |
| P04 | 1 | 1,050912 | 0,071643 | 1,050595 | 0,071206 |
| P25 | 35 | 1,071153 | 0,099164 | 1,075940 | 0,105598 |
| P11 | 35 | 1,071837 | 0,100086 | 1,076238 | 0,105998 |
| P05 | 35 | 1,071876 | 0,100139 | 1,076252 | 0,106016 |
| P18 | 35 | 1,071954 | 0,100243 | 1,076281 | 0,106055 |
| P13 | 1 | 0,500245 | 0,999293 | 0,505195 | 0,985089 |

Na holonomia \(\{1,4\}\), os 38 casos próximos são:
- 35 componentes da classe repetida P25;
- um componente de P24;
- um componente de P20;
- um componente de P04.

Portanto, **35/38 (92,11%) das células próximas da palavra-alvo nessa holonomia vêm de uma única classe repetida**, P25. Isso explica a amplificação ponderada. Na holonomia \(\{2,3\}\), P25 fica ligeiramente fora do corte de 0,10 bits; as três classes próximas são P24, P20 e P04, todas singleton.

## Por que \(R\) fica perto de 1?

A identidade probabilística reescreve o quociente como:
\[
R=\frac{\text{fração de }11111111\text{ dentro da classe}}
{\text{fração de }11111111\text{ no total da holonomia}}.
\]

A fração global da palavra é alta:
- \(\{1,4\}\): \(n_w/N=93,2613\%\);
- \(\{2,3\}\): \(n_w/N=92,9003\%\).

Nas três classes singleton que ficam mais próximas de \(R=1\), as frações internas também são altas:

| Classe | Fração interna \(\{1,4\}\) | \(R_{\{1,4\}}\) | Fração interna \(\{2,3\}\) | \(R_{\{2,3\}}\) |
|---|---:|---:|---:|---:|
| P24 | 96,1213% | 1,030667 | 95,4042% | 1,026953 |
| P20 | 97,0474% | 1,040597 | 96,4785% | 1,038517 |
| P04 | 98,0094% | 1,050912 | 97,6005% | 1,050595 |

Em P24, por exemplo, a diferença entre a fração interna e a global é de poucos pontos percentuais; a razão resultante fica próxima de 1. P25 tem fração interna de 99,8971% em \(\{1,4\}\), produzindo \(R=1,071153\), ainda dentro de 0,10 bits. Em \(\{2,3\}\), sua fração interna é 99,9551%, e \(R=1,075940\), logo fica pouco além do corte.

A decomposição logarítmica foi verificada numericamente:
\[
\log_2R=\log_2 n_{wch}+\log_2N_h-\log_2n_{wh}-\log_2n_{ch}.
\]
Os quatro termos individuais são grandes em módulo e se compensam; o resultado líquido é pequeno. Essa é uma compensação aritmética de marginais, não evidência de mecanismo causal.

## Conclusão

**Conclusão AH.7.27:** \`11111111\` é de fato a palavra mais concentrada entre as células positivas próximas de \(R=1\), mesmo após deduplicar as classes. A hipótese de que o padrão desapareceria ao retirar a multiplicidade foi refutada.

Entretanto, a magnitude da concentração ponderada na holonomia \(\{1,4\}\) é fortemente amplificada por P25: uma classe de multiplicidade 35 fornece 35 das 38 células próximas da palavra-alvo. Após dar um único voto a cada classe, a participação da palavra cai de 84,44% para 36,36%. Na holonomia \(\{2,3\}\), as três classes próximas são singleton, e a participação de 75% não depende de multiplicidade.

O padrão também é coerente com a alta prevalência global de \`11111111\`: sua fração global ultrapassa 92% em ambas as holonomias, e nas classes mais próximas as frações internas ficam apenas alguns pontos percentuais acima disso. Assim, a proximidade de \(R=1\) expressa semelhança entre proporções já elevadas.

Limites: censo descritivo finito; classes exatas e suas multiplicidades são as da partição certificada. Não se infere causalidade, invariância por isotopia, significado topológico intrínseco, significância estatística ou universalidade.

## Implementação e homologação

- Script: \`scripts/analyze_stage583cz3ah7_27_full_word_concentration.py\`.
- Testes: \`scripts/tests/test_stage583cz3ah7_27_word_concentration.py\` — cinco controles sintéticos aprovados.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-27.yml\`.
- CI: [49919894943 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49919894943).
- Artefato: 17053169568, \`borromean-stage583cz3ah7-27-word-concentration\`.
- SHA-256 ZIP: \`4496e6e462aae130f3e267eab3bf0efda324632e9664c32816b6bef82d5c813a\`.
- SHA-256 JSON: \`a9be9c141d01f60592f17f031375e9853d4c7eb9d488d9a027bc21640f6a0800\`.
