# Etapa 583-CZ.3-AH.7.26 — censo das razões de enriquecimento e proximidade da fronteira de sinal

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — censo integral de 627.270 células por holonomia, reconciliação das quatro reversões AH.7.24/AH.7.25, cinco testes sintéticos e CI concluída com sucesso.

## Pergunta

As quatro reversões de sinal são eventos isolados ou fazem parte de uma concentração de contribuições próximas da fronteira \(R=1\)?

Para cada componente \(c\), palavra D8 \(w\) e holonomia \(h\), foi calculada:
\[
R_{wch}=\frac{n_{wch}N_h}{n_{wh}n_{ch}}
=\frac{P(C=c\mid W=w,H=h)}{P(C=c\mid H=h)}.
\]
Quando as marginais são positivas, \(R>1\) indica sobre-representação relativa e \(R<1\), sub-representação. O sinal da contribuição KL é o sinal de \(\log_2 R\). A proximidade da fronteira foi medida por \(|\log_2 R|\), que é simétrica em torno de \(R=1\).

Política de zeros:
- \(n_{wch}=0\) com marginais positivas: \(R=0\), contado separadamente;
- marginal da palavra ou do componente igual a zero: \(R\) indefinido, contado separadamente;
- \(R=1\) exato: contado separadamente, sem classificação positiva ou negativa.

## Fontes e integridade

- AH.7.1: JSON SHA-256 \`42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87\`.
- 583-AB: JSON SHA-256 \`52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1\`.
- AH.7.16: JSON SHA-256 \`b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206\`.
- AH.7.17: JSON SHA-256 \`68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c\`.
- AH.7.20: JSON SHA-256 \`22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8\`.
- AH.7.24: JSON SHA-256 \`91c003ad665e701a807944cc6d5187df62f2e82d3eb59d6635424b7268530ed4\`.
- AH.7.25: JSON SHA-256 \`733160e6143afc071f5a3a9f36d6945543d869afc7a4ca69f828ee3759eb70ee\`.

O censo reconstruiu 20.909 componentes com \(C8>0\), 30 palavras D8 e as duas holonomias. Total: 627.270 células componente–palavra em cada holonomia. Os vetores por componente foram derivados das matrizes C8 cuja uniformidade intraclasse foi validada em AH.7.17. A ordem D8 veio de AH.7.20. As quatro células de reversão foram reconciliadas com os quocientes da AH.7.25.

## Resultados globais

| Holonomia | \(R>0\), marginais definidas | \(R=0\) | \(R\) indefinido |
|---|---:|---:|---:|
| \(\{1,4\}\) | 21.666 | 312.878 | 292.726 |
| \(\{2,3\}\) | 806 | 4.458 | 622.006 |

Em ambas as holonomias, 14 das 30 palavras têm marginal total zero. Na holonomia \(\{1,4\}\), nenhum componente tem marginal nula. Na holonomia \(\{2,3\}\), **20.580 componentes** têm massa nula, restando 329 com massa positiva. Isso explica grande parte da diferença no número de razões definidas; não se deve interpretar células indefinidas como \(R=0\).

Entre as razões positivas definidas:
- \(\{1,4\}\): 359 abaixo de 1, nenhuma exatamente 1 e 21.307 acima de 1.
- \(\{2,3\}\): 217 abaixo de 1, nenhuma exatamente 1 e 589 acima de 1.

Não foi encontrada razão exatamente igual a 1 nas células positivas observadas.

## Proximidade da fronteira \(R=1\)

A tabela apresenta a quantidade de células positivas com \(|\log_2 R|\) até o limite indicado.

| Distância em bits | \(\{1,4\}\) | \(\{2,3\}\) |
|---:|---:|---:|
| 0,01 | 1 | 0 |
| 0,05 | 6 | 1 |
| 0,10 | 45 | 4 |
| 0,25 | 188 | 148 |
| 0,50 | 225 | 255 |
| 1,00 | 345 | 302 |

Como membros de uma classe exata têm o mesmo vetor, também foi feita a contagem sem ponderar pela multiplicidade dos componentes. Foram encontrados 99 pares classe–palavra com \(R>0\) em \(\{1,4\}\) e 82 em \(\{2,3\}\). Dentro de \(|\log_2R|\le0,10\), há 11 pares classe–palavra na primeira holonomia e quatro na segunda. Portanto, a proximidade da fronteira é esparsa, não uma concentração generalizada.

### Células mais próximas

Na holonomia \(\{1,4\}\):
1. P20, palavra \`01101111\`: \(R=1,0031456213\), distância \(0,00453105\) bits.
2. P20, palavra \`00001001\`: \(R=0,9928067471\), distância \(0,01041517\) bits.
3. P24, palavra \`01011011\`: \(R=1,0122036702\), distância \(0,01749961\) bits.

Na holonomia \(\{2,3\}\):
1. P24, palavra \`11111111\`: \(R=1,0269528977\), distância \(0,03837001\) bits.
2. P20, palavra \`11111111\`: \(R=1,0385173610\), distância \(0,05452533\) bits.
3. P04, palavra \`11111111\`: \(R=1,0505945840\), distância \(0,07120605\) bits.

## As quatro reversões no censo

| Classe / palavra | Distância em \(\{1,4\}\) | Posição entre 21.666 | Distância em \(\{2,3\}\) | Posição entre 806 |
|---|---:|---:|---:|---:|
| P04 / \`00101101\` | 0,58249 | 265 | 0,56548 | 260 |
| P04 / \`01101111\` | 0,22742 | 188 | 0,19096 | 147 |
| P13 / \`00010111\` | 1,57642 | 466 | 0,55185 | 259 |
| P20 / \`00001001\` | 0,01042 | **2** | 0,11991 | 145 |

A leitura é importante: **apenas uma das quatro reversões é realmente muito próxima da fronteira em pelo menos uma holonomia** — P20/\`00001001\`, segunda célula positiva mais próxima de \(R=1\) em \(\{1,4\}\). P04 e P13 revertem sem estarem entre os casos mais próximos do limiar. O componente P20 também possui outra célula, \`01101111\`, ainda mais próxima de \(R=1\) em \(\{1,4\}\), mas ela não reverte: permanece acima de 1 nas duas holonomias.

## Conclusão

**Conclusão AH.7.26:** o censo não sustenta a hipótese de uma concentração ampla de razões próximas de \(R=1\). A fronteira é pouco ocupada, sobretudo na holonomia \(\{1,4\}\): apenas 45 das 21.666 razões positivas ficam a até 0,10 bits, e apenas uma fica a até 0,01 bits. Na holonomia \(\{2,3\}\), a fração relativa é maior, mas o universo de razões definidas é muito menor devido à massa nula em 20.580 componentes.

As quatro reversões não formam um conjunto homogêneo de casos quase críticos. P20/\`00001001\` é limítrofe em \(\{1,4\}\); P04 e P13 atravessam a fronteira a distâncias substancialmente maiores. Assim, a explicação por cruzamento \(R=1\) continua correta, mas a proximidade do limiar não é condição geral para a reversão.

O resultado é um censo descritivo exato da base finita e da partição adotada. Não implica causalidade, invariância por isotopia, significado topológico intrínseco, significância estatística ou universalidade.

## Implementação e homologação

- Script: \`scripts/analyze_stage583cz3ah7_26_enrichment_census.py\`.
- Testes: \`scripts/tests/test_stage583cz3ah7_26_enrichment_census.py\` — cinco controles sintéticos aprovados.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-26.yml\`.
- CI: [49919042809 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49919042809).
- Artefato: 17052639894, \`borromean-stage583cz3ah7-26-enrichment-census\`.
- SHA-256 ZIP: \`5e454cbfe754d5fd360ded5c2d3ab071372e2a8a74ac01fc3c47925b55b040d9\`.
- SHA-256 JSON: \`7cb1e6408a90b7c5e461c18b28285c72308f47640684883afd783df6d8ee51a8\`.
