# Etapa 583-CZ.3-AH.7.22 — localização intraclasse do cancelamento assinado

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — recomputação por componente, reconciliação com AH.7.20, testes sintéticos e CI aprovadas.

## Pergunta

As parcelas negativas da decomposição KL classe–palavra D8 estão concentradas em poucos componentes individuais ou distribuídas pelos membros das classes exatas?

A unidade de análise é o componente \(c\), e não uma divisão uniforme da contribuição da classe. Cada termo foi recalculado a partir das contagens do censo AH.7.1:

\[
k(w,c,h)=\frac{n_{wch}}{N_h}\log_2
\left(\frac{n_{wch}N_h}{n_{wh}n_{ch}}\right),
\]
com termo zero quando \(n_{wch}=0\). Para cada componente:
\[
P_c^{(h)}=\sum_w\max(k(w,c,h),0),\quad
N_c^{(h)}=\sum_w\min(k(w,c,h),0).
\]
As massas \(P,N\) são ponderadas por \(p(h)=N_h/\sum_{h'}N_{h'}\) somente depois da separação dos sinais em cada holonomia.

## Fontes, integridade e classes

- AH.7.1: run 49803451685, artifact 17008002286, JSON SHA-256 \`42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87\`.
- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 \`52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1\`.
- AH.7.16: run 49910985832, artifact 17051836325, JSON SHA-256 \`b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206\`.
- AH.7.17: run 49911648969, artifact 17050673060, JSON SHA-256 \`68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c\`.
- AH.7.20: run 49914222969, artifact 17052946470, JSON SHA-256 \`22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8\`.

A partição exata foi reconstruída pelo crosswalk AH.7.16 e validada pela invariância de matriz C8 intraclasse AH.7.17: 25 classes com caminhos, 20.909 componentes no grupo global, 284 no grupo de MI local positiva e 20.625 no complemento de MI local nula.

## Implementação e CI

- Script: \`scripts/analyze_stage583cz3ah7_22_component_cancellation.py\`.
- Testes sintéticos: \`scripts/tests/test_stage583cz3ah7_22_component_cancellation.py\` — quatro controles aprovados.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-22.yml\`.
- CI final: [49916503015 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49916503015).
- Artefato: 17051924925, \`borromean-stage583cz3ah7-22-component-cancellation\`.
- SHA-256 ZIP: \`ae12ef980275781376b32f11f3bc199a9ccfe5c882b427782a4d80dd541feaa1\`.
- SHA-256 JSON: \`ff6fa7f316007271773a9f7cf866e40728db57159e0c77c085fb089a88b0dd16\`.

A CI baixou os cinco artefatos de origem, verificou seus hashes, refez as matrizes por componente, calculou cada termo assinado e reconciliou, para cada classe, palavra e holonomia, a soma dos termos dos componentes com o vetor classe–D8 homologado em AH.7.20. O maior resíduo observado ficou abaixo de \(10^{-12}\) bits; as MI condicionais e ponderadas também foram recompostas dentro da tolerância.

## Resultados globais

A decomposição por componente, ponderada corretamente entre holonomias, recompõe:

| Parcela | Valor (bits) |
|---|---:|
| Massa positiva \(P\) | 0,2777005581638439 |
| Massa negativa \(N\) | −0,03431097052638754 |
| Líquido \(P+N\) | 0,24338958763745638 |

A massa líquida coincide com \(I(W;C\mid H)\). O censo contém **144 componentes com contribuição negativa**; todos os 144 também têm massa positiva não nula.

### Localização por classe exata

Oito classes contêm termos negativos. Quatro classes singleton respondem por 99,8435% de toda a massa negativa:

| Classe | Raiz | \(P\) (bits) | \(N\) (bits) | Líquido (bits) | Fração \(-N/P\) |
|---|---:|---:|---:|---:|---:|
| P13 | 82674 | 0,0751882073583 | −0,0221831782477 | 0,0530050291106 | 29,5035% |
| P20 | 332438 | 0,00691471964683 | −0,00417948451399 | 0,00273523513284 | 60,4433% |
| P04 | 545423 | 0,00826442125958 | −0,00405191647050 | 0,00421250478907 | 49,0284% |
| P24 | 175358 | 0,00569402804130 | −0,00384271037691 | 0,00185131766439 | 67,4867% |

P13 é a maior massa negativa absoluta. P24 tem a maior fração de cancelamento, mas sua massa negativa absoluta é a quarta maior.

As outras quatro classes negativas são classes repetidas de multiplicidade 35:
- P18 / CU-cohort-17: \(N=-2,57292\times10^{-5}\) bits;
- P05 / CU-cohort-20: \(N=-1,67207\times10^{-5}\) bits;
- P11 / CU-cohort-22: \(N=-1,11952\times10^{-5}\) bits;
- P25 / CU-cohort-21: \(N=-3,58223\times10^{-8}\) bits.

Os 140 membros dessas quatro coortes respondem, em conjunto, por apenas 0,1565% da massa negativa global. A contribuição negativa por membro é uniforme dentro de cada uma dessas classes, coerentemente com a invariância da matriz C8 demonstrada em AH.7.17.

### Concentração nos componentes

Os quatro componentes singleton listados acima são exatamente os quatro maiores contribuintes negativos individuais. Juntos somam 0,0342572896091 bits em valor absoluto, de um total de 0,0343109705264 bits negativos: **99,8435%**.

Portanto, a massa negativa não está uniformemente distribuída pelos 144 componentes afetados. Ela é quase inteiramente carregada por quatro componentes singleton. Os outros 140 componentes, pertencentes às quatro coortes repetidas, contribuem com a fração residual.

### Comparação entre holonomias

| Holonomia | Componentes negativos | Massa positiva (bits) | Massa negativa (bits) | Líquido (bits) |
|---|---:|---:|---:|---:|
| \(\{1,4\}\) | 144 | 0,276430225227256 | −0,034387454407731 | 0,242042770819525 |
| \(\{2,3\}\) | 109 | 0,279812550387011 | −0,034183812237452 | 0,245628738149559 |

Os 109 componentes negativos de \(\{2,3\}\) também são negativos em \(\{1,4\}\). Há 35 componentes negativos apenas em \(\{1,4\}\), todos membros da classe P25; nenhum componente é exclusivo de \(\{2,3\}\).

### Estratos de MI local

No grupo de MI local positiva:
- \(P=0,27271099443079283\) bits;
- \(N=-0,03412746399175929\) bits;
- líquido \(=0,23858353043903355\) bits;
- os mesmos 144 componentes apresentam termos negativos.

No complemento de MI local nula:
- \(P=0,006208019795495438\) bits;
- \(N=0\);
- líquido \(=0,006208019795495438\) bits;
- nenhum componente apresenta parcela negativa.

O padrão de localização do cancelamento permanece inteiramente no grupo de MI local positiva.

## Correção metodológica associada à AH.7.21

A recomputação intraclasse mostrou que, ao agregar holonomias, os sinais precisam ser separados antes da ponderação. A primeira implementação AH.7.21 havia combinado vetores assinados entre holonomias antes de calcular \(P,N\), permitindo cancelamento artificial entre estratos. A correção foi registrada no diário AH.7.21 e homologada pela CI 49916083698. Os totais desta etapa coincidem com os valores corrigidos de AH.7.21.

## Conclusão e limites

**Conclusão AH.7.22:** no censo analisado, o cancelamento negativo é fortemente localizado. Quatro componentes singleton respondem por 99,8435% da massa negativa global. Os 140 componentes negativos restantes pertencem a quatro classes repetidas e somam apenas 0,1565%. A incidência negativa entre holonomias é aninhada: os 109 casos de \(\{2,3\}\) estão contidos nos 144 casos de \(\{1,4\}\), e os 35 casos exclusivos de \(\{1,4\}\) pertencem à classe P25.

A análise descreve uma decomposição algébrica de um censo finito ponderado. Não atribui causalidade ou relevância topológica individual aos componentes, não implica amostragem IID, significância estatística, invariância por isotopia ou universalidade.
