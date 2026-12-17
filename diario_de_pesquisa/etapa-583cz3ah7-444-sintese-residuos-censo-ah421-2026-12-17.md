# Etapa 583-CZ.3-AH.7.444 — síntese do diagnóstico de resíduos no censo AH.421

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Objetivo

Consolidar as etapas AH.7.438–AH.7.443 em uma leitura matemática única, preservando a distinção entre contagens, incidências, taxas descritivas e sensibilidade determinística. A etapa AH.7.441 permanece em validação; seus resultados são identificados como provisórios.

## Universo e condicionamento

O universo analisado contém 578 cenários válidos, agrupados em 153 pares distintos de arestas. A classificação árvore–árvore, corda–árvore e corda–corda é relativa à árvore-base fixa AH.421. Os 15 cenários com pelo menos um canal residual distribuem-se em oito pares afetados: três árvore–árvore e cinco corda–árvore.

Esses números descrevem o censo finito e a representação escolhida. Não são amostra aleatória de uma população de grafos, nem autorizam inferência probabilística ou causal.

## Síntese dos resultados homologados

### 1. Estrutura por classe geométrica

| Classe | Pares | Cenários | Cenários residuais | Taxa da união |
|---|---:|---:|---:|---:|
| Árvore–árvore | 21 | 72 | 6 | 8,333% |
| Corda–árvore | 77 | 286 | 9 | 3,147% |
| Corda–corda | 55 | 220 | 0 | 0% |
| **Total** | **153** | **578** | **15** | **2,595%** |

A maior taxa descritiva ocorre em árvore–árvore; a maior quantidade absoluta de cenários residuais ocorre em corda–árvore. A classe corda–corda não apresentou resíduos neste censo. Nenhuma dessas observações estabelece causalidade ou uma regra universal.

### 2. Coocorrência dos canais

A partição exclusiva dos cenários é:

| Estado | Cenários |
|---|---:|
| Nenhum canal residual | 563 |
| Apenas primário | 1 |
| Apenas secundário | 12 |
| Ambos | 2 |
| **Total** | **578** |

As marginais são |P|=3 e |S|=14; a interseção é |P∩S|=2 e a união |P∪S|=15. Logo, a soma das marginais (17) não é a contagem de cenários residuais distintos (15). Os dois cenários simultâneos pertencem à classe corda–árvore.

### 3. Cruzamento entre classe e canal

- Árvore–árvore: 6 cenários apenas secundários.
- Corda–árvore: 1 apenas primário, 6 apenas secundários e 2 em ambos.
- Corda–corda: 220 cenários sem resíduo.

Assim, todos os três cenários com canal primário estão na classe corda–árvore; o canal secundário aparece em seis cenários árvore–árvore e oito corda–árvore.

### 4. Agregação e normalização por exposição

AH.7.438 preserva a atribuição de cada cenário às duas arestas participantes e agrega incidências por componente do suporte. AH.7.439 distingue taxa agrupada (incidências divididas pela exposição agregada) de média das taxas por aresta (peso igual para cada aresta). Essas medidas respondem a perguntas diferentes e não devem ser confundidas nem interpretadas como probabilidades. Os valores numéricos detalhados de AH.7.439 permanecem nos artefatos da CI; esta síntese não os reconstrói sem o artefato.

## Sensibilidade leave-one-pair-out — AH.7.441 (provisória)

A execução integral anterior reportou taxa global de 2,595%, mínimo leave-one-pair-out de 2,091%, máximo de 2,613% e amplitude de 0,523 ponto percentual. Por classe, reportou:

| Classe | Taxa integral | Mínimo LOO | Máximo LOO |
|---|---:|---:|---:|
| Árvore–árvore | 8,333% | 5,882% | 8,824% |
| Corda–árvore | 3,147% | 2,128% | 3,191% |
| Corda–corda | 0% | 0% | 0% |
| Global | 2,595% | 2,091% | 2,613% |

A amplitude é uma variação determinística sob exclusão de um par completo, não intervalo de confiança, bootstrap ou estimativa de incerteza amostral. Como a suíte unitária da primeira execução falhou por expectativa incorreta no fixture sintético, e as novas execuções ainda não concluíram, esses valores são provisórios e AH.7.441 não está homologada. A conclusão desta síntese deve ser revisada após CI verde.

## Conclusões que os dados sustentam

1. No censo finito associado à árvore-base AH.421, 15 de 578 cenários válidos têm ao menos um canal residual.
2. Os canais não são disjuntos: dois cenários pertencem simultaneamente a P e S.
3. Os resíduos observados estão distribuídos entre as classes árvore–árvore e corda–árvore; nenhum foi observado em corda–corda.
4. A taxa por classe e a contagem absoluta produzem ordenações distintas: árvore–árvore tem maior taxa; corda–árvore tem mais cenários residuais.
5. Agregação por componente, normalização por exposição e exclusão de pares são diagnósticos complementares, com denominadores e interpretações diferentes.

## O que não foi demonstrado

- que a classe geométrica cause ou determine os resíduos;
- que a ausência de resíduos em corda–corda persista sob outra árvore-base, ponderação ou família de perturbações;
- independência entre cenários, pares ou arestas;
- qualquer distribuição probabilística ou intervalo inferencial;
- invariância topológica, propriedade de nós/enlaces ou consequência dos movimentos de Reidemeister;
- generalização para grafos arbitrários ou para outros censos.

## Rastreabilidade e estado

- AH.7.438 — CI `50085720199`, homologada.
- AH.7.439 — CI `50085382131`, homologada.
- AH.7.440 — CI `50085618580`, homologada.
- AH.7.441 — cálculo integral executado, teste corrigido; novas CIs `50087172354` e `50087120314` ainda em andamento na última consulta. Não homologada.
- AH.7.442 — CI `50086247442`, homologada.
- AH.7.443 — CI `50086487319`, homologada.

**Estado da AH.7.444:** síntese documental preliminar, limitada aos resultados homologados e aos números provisórios explicitamente identificados. A consolidação final depende da conclusão e aprovação da AH.7.441.

## Escopo lógico

Os resultados homologados são verificações computacionais de contagens e invariantes de conservação em um censo finito. A etapa não reivindica novidade bibliográfica, prova universal ou resultado topológico. A relação entre o diagnóstico combinatório do grafo ponderado e a teoria dos nós permanece uma questão de modelagem e interpretação, a ser justificada separadamente.
