# Etapa 583-CZ.3-AH.7.24 — transições de sinal componente–palavra D8 entre holonomias

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — recomputação componente a componente, reconciliação exata com AH.7.20/AH.7.23, seis testes sintéticos e CI aprovada.

## Pergunta

As quatro reversões de sinal classe–palavra identificadas em AH.7.23 são fenômenos de componentes individuais ou resultam de compensações internas entre membros de classes repetidas?

A auditoria calcula diretamente, para cada componente \(c\), palavra D8 \(w\) e holonomia \(h\):
\[
k(w,c,h)=\frac{n_{wch}}{N_h}\log_2
\left(\frac{n_{wch}N_h}{n_{wh}n_{ch}}\right),
\]
com termo zero quando \(n_{wch}=0\). Compara-se o sinal de \(k(w,c,\{1,4\})\) com o de \(k(w,c,\{2,3\})\), usando tolerância de zero \(10^{-15}\) bits. Desaparecimento de termo (\(+\to0\), \(-\to0\)) é separado de reversão efetiva (\(+\leftrightarrow-\)).

## Fontes e integridade

- AH.7.1: run 49803451685, artifact 17008002286, JSON SHA-256 \`42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87\`.
- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 \`52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1\`.
- AH.7.16: run 49910985832, artifact 17051836325, JSON SHA-256 \`b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206\`.
- AH.7.17: run 49911648969, artifact 17050673060, JSON SHA-256 \`68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c\`.
- AH.7.20: run 49914222969, artifact 17052946470, JSON SHA-256 \`22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8\`.
- AH.7.23: run 49917108484, artifact 17054895793, JSON SHA-256 \`e3f1cbcad970a11bf67e20b9a34eff8aa2bd402f5833ba97235fc01f15f542e8\`.

A partição por classe foi reconstruída pelo crosswalk AH.7.16 e pela invariância de matrizes C8 de AH.7.17. Foram considerados os 20.909 componentes com \(C8>0\), em 22 classes exatas, com 30 palavras D8 por componente: **627.270 células componente–palavra**.

## Implementação e CI

- Script: \`scripts/analyze_stage583cz3ah7_24_component_word_sign_transitions.py\`.
- Testes: \`scripts/tests/test_stage583cz3ah7_24_component_word_sign_transitions.py\` — seis controles sintéticos aprovados.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-24.yml\`.
- CI: [49917851991 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49917851991).
- Artefato: 17054848078, \`borromean-stage583cz3ah7-24-component-word-sign-transitions\`.
- SHA-256 ZIP: \`e5f2111187a208d23048ac397da8fbec985d541d8adfa1d3717f237bcd8eefd5\`.
- SHA-256 JSON: \`91c003ad665e701a807944cc6d5187df62f2e82d3eb59d6635424b7268530ed4\`.

A CI baixou e verificou os seis artefatos de origem, reconstruiu as classes e as matrizes por componente, calculou os termos assinados individuais nas duas holonomias, reconciliou os vetores classe–D8 de AH.7.20 e reproduziu as contagens classe–palavra de AH.7.23 após ponderação pela multiplicidade.

## Resultado global

| Transição componente–palavra | Células |
|---|---:|
| \(0\to0\) | 605.604 |
| \(+\to0\) | 20.720 |
| \(+\to+\) | 586 |
| \(-\to-\) | 216 |
| \(-\to0\) | 140 |
| \(-\to+\) | 3 |
| \(+\to-\) | 1 |
| **Total** | **627.270** |

Existem exatamente **quatro reversões efetivas**, distribuídas em **três componentes individuais**. São os mesmos quatro eventos classe–palavra de AH.7.23, e todos pertencem a classes singleton:

| Raiz do componente | Classe | Palavra D8 | \(H=\{1,4\}\) (bits) | \(H=\{2,3\}\) (bits) | Transição |
|---:|---|---|---:|---:|---|
| 545423 | P04 | 00101101 | −6,32472245×10⁻⁷ | +2,85294797×10⁻⁷ | −→+ |
| 545423 | P04 | 01101111 | −9,78645154×10⁻⁶ | +5,32337560×10⁻⁶ | −→+ |
| 82674 | P13 | 00010111 | +1,06317512×10⁻⁸ | −7,93292934×10⁻¹⁰ | +→− |
| 332438 | P20 | 00001001 | −5,30812407×10⁻⁸ | +2,52004526×10⁻⁷ | −→+ |

P04 tem duas reversões; P13 e P20 têm uma cada. Nenhum componente de classe repetida apresenta reversão \(+\leftrightarrow-\).

## Uniformidade intraclasse e ausência de compensação interna

O maior espalhamento absoluto entre os termos por componente, para qualquer palavra D8 e qualquer holonomia dentro de uma mesma classe exata, é **zero bits** na representação computacional usada. Isso confirma que todos os membros de cada classe repetida têm os mesmos vetores de contribuição componente–D8, em acordo com a invariância de matriz C8 já homologada em AH.7.17.

Consequentemente:
- cada reversão agregada de AH.7.23 é realizada pelo componente singleton correspondente;
- as classes repetidas não escondem reversões internas opostas que se anulem na soma;
- as transições de classe repetida reproduzem-se por repetição uniforme do mesmo padrão em cada membro.

A reconciliação componente → classe → palavra D8 tem erro absoluto máximo **0,0 bits** nas duas holonomias, para as 22 classes e 30 palavras. As contagens de transição da AH.7.23, multiplicadas pela multiplicidade de cada classe, coincidem exatamente com as 627.270 células individuais.

## Desaparecimentos e estabilidade negativa

As 140 células \(-\to0\) correspondem a quatro classes repetidas de multiplicidade 35: P05, P11, P18 e P25, uma palavra em cada classe. Em particular, P25 não reverte sinal: apresenta desaparecimento de um termo negativo, como já observado em AH.7.23.

Há 216 células \(-\to-\), também em classes repetidas; são termos negativos persistentes, não reversões. Os 20.720 casos \(+\to0\) são desaparecimentos de termos positivos, igualmente distintos de reversão.

Por holonomia:
- \(\{1,4\}\): 144 componentes têm pelo menos um termo negativo;
- \(\{2,3\}\): 109 componentes têm pelo menos um termo negativo.

A tolerância de sinal é \(10^{-15}\) bits; o menor termo não nulo observado tem módulo \(1,641628425516578\times10^{-10}\) bits, mais de cinco ordens de grandeza acima do limiar.

## Conclusão e limites

**Conclusão AH.7.24:** as quatro reversões de sinal classe–palavra D8 da AH.7.23 são exatamente quatro eventos individuais em três componentes singleton (raízes 545423, 82674 e 332438). Nenhuma classe repetida contém reversão; suas contribuições por componente são idênticas dentro de cada classe. Assim, as reversões não resultam de compensações internas entre membros de classes repetidas. O fenômeno de P25 continua sendo desaparecimento \(-\to0\), não reversão.

O resultado é uma propriedade descritiva e algébrica deste censo finito e desta decomposição ponderada. Não estabelece causalidade, significância estatística, invariância por isotopia, interpretação topológica intrínseca ou universalidade.
