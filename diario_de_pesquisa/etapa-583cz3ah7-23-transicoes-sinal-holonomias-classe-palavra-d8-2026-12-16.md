# Etapa 583-CZ.3-AH.7.23 — transições de sinal entre holonomias por classe exata e palavra D8

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — comparação reproduzível, cinco testes sintéticos e CI aprovada.

## Pergunta e método

Para cada classe exata \(C\) e palavra D8 \(w\), comparar o sinal da contribuição assinada de KL em \(H=\{1,4\}\) com o sinal em \(H=\{2,3\}\). Distinguir:
- sinal persistente positivo ou negativo;
- termo nulo nas duas holonomias;
- desaparecimento de termo (\(+\to0\) ou \(-\to0\));
- reversão efetiva (\(+\to-\) ou \(-\to+\)).

A classificação é feita sobre os vetores classe–D8 por holonomia já auditados em AH.7.20, com tolerância de zero \(10^{-15}\) bits. O menor termo não nulo observado tem módulo \(7,932929343272575\times10^{-10}\) bits, mais de cinco ordens de grandeza acima da tolerância. As duas partições de classes foram verificadas como idênticas dentro de cada grupo; vetores têm 30 entradas finitas e somam exatamente os totais de classe e MI por holonomia, dentro de \(10^{-12}\) bits.

## Fonte e integridade

- AH.7.20: run 49914222969, artifact 17052946470.
- JSON de entrada SHA-256: \`22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8\`.
- Script: \`scripts/analyze_stage583cz3ah7_23_holonomy_sign_transitions.py\`.
- Testes: \`scripts/tests/test_stage583cz3ah7_23_holonomy_sign_transitions.py\` — cinco controles sintéticos aprovados.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-23.yml\`.
- CI: [49917108484 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49917108484).
- Artefato: 17054895793, \`borromean-stage583cz3ah7-23-holonomy-sign-transitions\`.
- SHA-256 ZIP: \`0844169353870c2c5241f336283f3fbeee0c55b0f5c3e48fb3717c5ccebf061c\`.
- SHA-256 JSON: \`e3f1cbcad970a11bf67e20b9a34eff8aa2bd402f5833ba97235fc01f15f542e8\`.

## Resultado global

Há 22 classes exatas presentes nas duas holonomias e 30 palavras D8, totalizando 660 células classe–palavra.

| Transição de sinal | Células |
|---|---:|
| \(+\to+\) | 66 |
| \(-\to-\) | 12 |
| \(0\to0\) | 561 |
| \(+\to0\) | 13 |
| \(-\to0\) | 4 |
| \(-\to+\) | 3 |
| \(+\to-\) | 1 |
| **Total** | **660** |

Há **quatro reversões efetivas de sinal** (0,606% das células), distribuídas em três classes singleton: P04, P13 e P20. Três reversões são de negativo para positivo; uma é de positivo para negativo. Não há reversão efetiva em nenhuma classe de multiplicidade 35.

### Reversões identificadas

| Classe | Palavra D8 | \(H=\{1,4\}\) (bits) | \(H=\{2,3\}\) (bits) | Transição |
|---|---|---:|---:|---|
| P04 | 00101101 | −6,32472245×10⁻⁷ | +2,85294797×10⁻⁷ | −→+ |
| P04 | 01101111 | −9,78645154×10⁻⁶ | +5,32337560×10⁻⁶ | −→+ |
| P13 | 00010111 | +1,06317512×10⁻⁸ | −7,93292934×10⁻¹⁰ | +→− |
| P20 | 00001001 | −5,30812407×10⁻⁸ | +2,52004526×10⁻⁷ | −→+ |

P04 contém duas das quatro reversões. P13 e P20 contêm uma cada. P24, embora tenha sido uma das quatro classes com maior massa negativa intracomponente em AH.7.22, não apresenta reversão de sinal classe–palavra: mantém 14 termos positivos nas duas holonomias, um termo negativo nas duas e 15 zeros nas duas.

## P25 e as transições sem reversão

P25 é a classe repetida CU-cohort-21, multiplicidade 35. Não apresenta reversão \(+\leftrightarrow-\). Sua tabela contém:
- três termos \(+\to+\);
- um termo \(-\to0\), na palavra D8 \`00110011\`, de \(-5,736890921386325\times10^{-8}\) para zero;
- 26 termos \(0\to0\).

O desaparecimento de termos negativos \(-\to0\) ocorre em quatro classes repetidas de multiplicidade 35: P05, P11, P18 e P25, uma célula em cada classe. Portanto, P25 compartilha esse padrão de desaparecimento com outras três coortes, mas não pertence ao conjunto das classes com reversão efetiva.

Há ainda 13 transições \(+\to0\), distribuídas por classes repetidas. Desaparecimento e reversão são fenômenos distintos e não foram somados como se fossem a mesma ocorrência.

## Estratos de informação mútua local

No grupo de MI local positiva (12 classes, 360 células) aparecem as mesmas quatro reversões: três \(-\to+\) e uma \(+\to-\), nas classes P04, P13 e P20.

No complemento de MI local nula (10 classes, 300 células):
- 290 células são \(0\to0\);
- 10 são \(+\to0\);
- nenhuma célula apresenta contribuição negativa ou reversão.

O grupo de MI local positiva é subconjunto do grupo global; os dois recortes não são amostras independentes e suas contagens não devem ser somadas como universos disjuntos.

## Conclusão e limites

**Conclusão AH.7.23:** a reversão de sinal entre as duas holonomias é rara e concentrada em três classes singleton (P04, P13, P20), envolvendo quatro palavras D8. P04 responde por metade das reversões. P25 não reverte sinal; apresenta um desaparecimento negativo \(-\to0\) em uma palavra, padrão que também aparece em P05, P11 e P18. As classes repetidas não apresentam reversão \(+\leftrightarrow-\).

O resultado descreve exatamente a decomposição classe–palavra D8 do censo finito e sua comparação entre dois estratos de holonomia. Não demonstra causa, invariância por isotopia, significado topológico intrínseco de uma classe, significância estatística ou universalidade. A contribuição classe–palavra agregada não autoriza atribuir cada reversão a uma componente individual sem uma decomposição adicional por componente e por palavra.
