# Etapa 583-CZ.3-AH.7.21 — auditoria do cancelamento assinado classe–palavra D8

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — implementação, testes sintéticos, reconciliação e CI aprovadas.

## Pergunta

Quantificar onde ocorre o cancelamento entre parcelas classe–palavra D8 assinadas, identificar classes e palavras que concentram os termos negativos e verificar se as marginais KL permanecem não negativas.

## Definições

Para cada classe exata \(j\), palavra D8 \(w\), holonomia \(h\) e grupo \(g\):

\[
P=\sum \max(K_{jwh},0),\qquad N=\sum \min(K_{jwh},0),\qquad L=P+N.
\]

A fração de cancelamento é \(\rho=-N/P\) quando \(P>0\); quando \(P=0\), fica indefinida (null). O cálculo global pondera separadamente \(P,N,L\) por \(p(h)=N_h/\sum N_h\), antes de agregar holonomias.

## Fontes e integridade

- AH.7.20: run 49914222969, artifact 17052946470.
- JSON de entrada SHA-256: \`22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8\`.
- ZIP do artefato AH.7.20: SHA-256 \`220a1fe162b5a612c7fb5b5815c14b1e460df67483ff2e0f5bd5f20a4e039625\`.
- D8: 30 palavras em cada vetor.
- Tolerância absoluta: \(10^{-12}\) bits.

## Implementação

- Script: \`scripts/analyze_stage583cz3ah7_21_signed_cancellation.py\`.
- Testes: \`scripts/tests/test_stage583cz3ah7_21_signed_cancellation.py\`.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-21.yml\`.
- Sete testes sintéticos aprovados: cancelamento parcial, ausência de cancelamento, massa positiva nula, líquido zero com parcelas não nulas, marginal de palavra não negativa com parcelas negativas entre classes, ponderação entre holonomias com massas distintas e estratos aninhados.
- A CI baixou o artefato AH.7.20, conferiu o SHA-256 do JSON de entrada, executou os testes, recompôs as marginais por classe e por palavra, ponderou as holonomias e publicou o artefato final.

**CI:** [49915118684 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49915118684).  
**Artefato:** \`17053156480\`, \`borromean-stage583cz3ah7-21-signed-cancellation-audit\`.  
**SHA-256 ZIP:** \`4c78a42b6e5118e49c2503eb264c4c812db1f4b8e87dc704b0c2f3cab49bd595\`.  
**SHA-256 JSON:** \`36d5b69e05852e0b3244106e3f09926f9642bd0561e7aa5ad5465b48d55324b0\`.

## Resultados globais

| Parcela | Valor (bits) |
|---|---:|
| Soma positiva \(P\) | 0,27769841821770963 |
| Soma negativa \(N\) | −0,03430883058025322 |
| Líquido \(P+N\) | 0,24338958763745638 |

O líquido recompõe a MI condicional global homologada em AH.7.20. A massa negativa equivale a aproximadamente 12,36% da massa positiva total.

### Por classe exata

Oito das 22 classes globais têm cancelamento estritamente positivo.

| Classe | \(P\) (bits) | \(N\) (bits) | Líquido (bits) | \(\rho\) |
|---|---:|---:|---:|---:|
| P13 | 0,07518820706035925 | −0,022183177949780863 | 0,05300502911057839 | 29,5035% |
| P20 | 0,006914686501831828 | −0,004179451368989839 | 0,00273523513284199 | 60,4431% |
| P04 | 0,008262314756386831 | −0,004049809967312510 | 0,004212504789074321 | 49,0154% |
| P24 | 0,005694028041298365 | −0,003842710376913121 | 0,001851317664385245 | 67,4867% |

P13 tem a maior massa negativa absoluta. P24 apresenta a maior fração de cancelamento entre as classes globais: aproximadamente 67,49%.

### Por palavra D8

| Palavra | \(P\) (bits) | \(N\) (bits) | Líquido (bits) | \(\rho\) |
|---|---:|---:|---:|---:|
| \`11111111\` | 0,07706010965575856 | −0,022183059409622306 | 0,05487705024613625 | 28,7867% |
| \`00000000\` | 0,19825542296082074 | −0,012065903269217032 | 0,18618951969160372 | 6,0860% |
| \`01101111\` | 0,000125664150133972 | −0,000056951991776324 | 0,000068712158357648 | 45,3208% |
| \`00101101\` | 0,000017836458950365 | −0,000003016263152948 | 0,000014820195797417 | 16,9107% |

As palavras \`11111111\` e \`00000000\` concentram a maior parte da massa negativa absoluta. Suas marginais líquidas permanecem positivas.

## Comparação por estrato

### Grupo de MI local positiva

- MI do grupo: 0,23858353043903358 bits.
- Soma positiva: 0,27270886950126083 bits.
- Soma negativa: −0,03412533906222728 bits.
- Oito das 12 classes apresentam cancelamento.
- A palavra \`11111111\` concentra −0,02225420476656324 bits em parcelas negativas; \`00000000\`, −0,01181116754743024 bits.

### Complemento de MI local nula

- MI do grupo: 0,006208019795495438 bits.
- Soma positiva e líquida: 0,006208019795495438 bits.
- Soma negativa: exatamente zero no artefato.
- Nenhuma das dez classes apresenta parcela negativa.
- Na holonomia \`{2,3}\`, a MI é zero.

A separação é nítida no censo: os cancelamentos assinados observados estão inteiramente no grupo de MI local positiva. Os grupos são os estratos definidos no protocolo e não são tratados como amostras independentes.

## Comparação entre holonomias no grupo global

- \(H=\{1,4\}\): oito classes com cancelamento; \(P=0,2764302252272555\), \(N=-0,03438745440773089\), líquido \(0,24204277081952466\) bits.
- \(H=\{2,3\}\): sete classes com cancelamento; \(P=0,2798125503870111\), \(N=-0,034183812237452205\), líquido \(0,24562873814955885\) bits.

A agregação global usa os pesos de massa das holonomias. Não foi usada soma direta dos valores condicionais.

## Distribuição de \(\rho\)

No grupo global, considerando as 22 classes com \(P>0\):
- mínimo: 0;
- primeiro quartil: 0;
- mediana: 0;
- terceiro quartil: 0,0008503727311455105;
- máximo: 0,6748667813088074.

A mediana nula decorre de mais da metade das classes não apresentar cancelamento; não significa que o fenômeno esteja ausente nas classes afetadas.

## Reconciliações e conclusão

A CI confirmou:
1. \(P+N=L\) para cada classe e palavra;
2. soma de classes recompõe cada marginal D8;
3. soma das palavras e soma das classes recompõem a MI de cada holonomia;
4. ponderação das holonomias recompõe a MI global;
5. sete testes sintéticos aprovados;
6. integridade SHA-256 do artefato AH.7.20 de entrada.

**Conclusão AH.7.21:** o cancelamento assinado está localizado nas parcelas de MI local positiva, com concentração absoluta na classe P13 e nas palavras D8 \`11111111\` e \`00000000\`. A classe P24 tem a maior fração de cancelamento global, embora não a maior massa cancelada. O complemento de MI local nula não contém parcelas negativas no censo auditado.

A interpretação permanece algébrica e descritiva do censo empírico finito. Não implica IID, significância estatística, causalidade, estabilidade topológica ou invariância sob isotopia de enlaces.


## Retificação de ponderação entre holonomias — 16/12/2026

A auditoria intraclasse AH.7.22 identificou uma falha na agregação global da primeira versão desta etapa: o vetor assinado classe–D8 era ponderado entre holonomias antes da separação de sinais. Quando um mesmo termo muda de sinal entre holonomias, esse procedimento cancela parcelas positivas e negativas entre estratos e subestima as massas assinadas.

A definição correta é ponderar separadamente as massas positivas e negativas em cada holonomia:
\[
P_{\mathrm{global}}=\sum_h p(h)\sum_{j,w}\max(K_{jwh},0),\qquad
N_{\mathrm{global}}=\sum_h p(h)\sum_{j,w}\min(K_{jwh},0).
\]
A soma líquida continua sendo \(P+N=I(W;C\mid H)\). O vetor líquido classe–D8 ponderado permanece útil, mas não pode ser usado para reconstruir as massas positivas e negativas depois do pooling.

A implementação foi corrigida em \`scripts/analyze_stage583cz3ah7_21_signed_cancellation.py\`; foi acrescentado teste de regressão com reversão de sinal entre duas holonomias. **Oito testes sintéticos passaram.**

**CI corretiva:** [49916083698 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49916083698).  
**Artefato corrigido:** 17055045283.  
**SHA-256 ZIP:** \`eaacac9d4ef1ca79eed547bd2737c331984918d062063b2363267884c4220da3\`.  
**SHA-256 JSON:** \`d90e3d24c95ba125d348c8e270ce7d1763c4e98cc33edea88bbeeae6332c1239\`.

Valores globais corrigidos:
- \(P=0,2777005581638439\) bits;
- \(N=-0,03431097052638754\) bits;
- \(L=P+N=0,24338958763745638\) bits.

No grupo de MI local positiva: \(P=0,27271099443079283\), \(N=-0,03412746399175929\), \(L=0,23858353043903355\) bits. No complemento de MI local nula, \(P=L=0,006208019795495439\) bits e \(N=0\).

A retificação altera as massas assinadas e frações de cancelamento agregadas, não a MI líquida, a ordenação por maior massa negativa das quatro classes líderes, nem as marginais D8 líquidas. Todos os números anteriores de \(P,N,\rho\) globais nesta etapa ficam superseded por esta seção.
