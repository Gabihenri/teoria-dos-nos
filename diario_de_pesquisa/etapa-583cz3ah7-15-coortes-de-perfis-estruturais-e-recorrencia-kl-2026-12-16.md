# Etapa 583-CZ.3-AH.7.15 — coortes de perfis estruturais e recorrência KL

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.14 encontrou associação descritiva moderada entre recorrência top-10 e heterogeneidade dos graus/rótulos, além de forte contraste de tamanho entre componentes que aparecem e os que nunca aparecem. O censo 583-AB contém assinaturas estruturais exatas de 40.709 componentes, agrupadas em 26 perfis.

A AH.7.15 pergunta se a recorrência interclasses se concentra em algumas dessas coortes de perfil e se o padrão é produzido por poucos componentes singleton ou por famílias repetidas de 35 ou mais componentes.

## Definição do perfil

Perfil estrutural exato (não confundir com classe de isomorfismo):
[
(r,c,e,H_R,H_C,H_{F_5}),
]
onde (r,c,e) são vértices-linha, vértices-coluna e arestas; (H_R,H_C) são histogramas completos de graus de cada lado; (H_{F_5}) é o histograma completo dos rótulos de coeficiente (1,2,3,4).

O perfil é serializado canonicamente e recebe SHA-256 estável. A multiplicidade 583-AB é a contagem de componentes com o mesmo perfil. Não se inferirá isomorfismo apenas da igualdade do perfil.

## Universo e cruzamento

- 40.709 componentes não triviais em 583-AB; 26 perfis exatos.
- 35.294 componentes com caminhos em AH.7.1; junção por raiz DSU operacional.
- 5.415 componentes 583-AB sem caminhos AH.7.1 ficam fora do universo C8 e são reportados separadamente.
- Recorrência AH.7.13: top-1/top-5/top-10 por raiz, classe D8, sinal e direção.

## Métricas por perfil

Para cada perfil no subconjunto AH.7.1:
- multiplicidade total no grafo e multiplicidade com caminhos;
- quantidade com C8 positivo e zero; soma e mediana de C8;
- soma de aparições top-1/top-5/top-10;
- quantidade e fração de componentes que aparecem pelo menos uma vez no top-10;
- aparições top-10 por componente;
- participação do perfil nas aparições top-10 e participação no universo de componentes; razão entre as participações (enriquecimento descritivo);
- distribuição das contagens top-10 por componente (incluindo zeros);
- raízes individuais com recorrência positiva.

Análise primária: grupo global, contribuições positivas, H={1,4} e H={2,3}. Análises secundárias: sinal negativo em módulo e grupo de MI local positiva; grupos aninhados não são replicações independentes. O complemento de MI local nula não tem classes elegíveis.

## Controles

- AH.7.1 fixo: run 49803451685, artifact 17008002286, JSON SHA-256 `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 `52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1`.
- AH.7.13: run 49908566904, artifact 17050436602, JSON SHA-256 `cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d`.
- Reconciliar 26 perfis e 40.709 componentes em 583-AB; 35.294 raízes AH.7.1 cobertas; 5.415 sem caminhos; 20.909 C8 positivos e 14.385 C8 zero.
- Recalcular as contagens top-1/top-5/top-10 das listas por classe AH.7.13.
- Testes sintéticos para assinatura igual/diferente, multiplicidade, distribuição com zeros, soma de aparições, participação e enriquecimento.

## Limites

A unidade de agrupamento é um perfil de invariantes, não necessariamente uma classe de isomorfismo. Enriquecimento é uma razão descritiva, não um teste de significância. As listas AH.7.13 são truncadas em top-10; não se infere recorrência fora desse corte. Não há IID, causalidade, mecanismo topológico ou invariância demonstrados.


## Implementação e homologação

**CI final:** [49910444190 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49910444190).  
**Artefato:** `17050527546`, `borromean-stage583cz3ah7-15-profile-cohort-recurrence`.  
**SHA-256 ZIP:** `92466ff4ae9390210e851205f06170a79ebf703bfacdb02ae187a2f37b298e58`.  
**SHA-256 JSON:** `882edc472171568abe67f72651e326987ced5b0799ff0b8d7e2e7fdc02f415cf`, conferido com o manifesto interno.

Quatro testes sintéticos passaram na CI final. Duas primeiras execuções falharam porque o fixture de teste não incluía todos os roots presentes nas listas top-10; o fixture foi completado e a execução final passou nos testes, downloads, reconciliação e upload. Nenhum dado de entrada ou resultado científico foi alterado para contornar o teste.

## Cobertura e partição de perfis

- 40.709 componentes não triviais em 583-AB, particionados em **26 perfis estruturais exatos**.
- 35.294 raízes AH.7.1, todas cruzadas sem perda com 583-AB.
- **25 dos 26 perfis** aparecem no universo AH.7.1 com caminhos.
- 5.415 componentes 583-AB ficam fora do universo AH.7.1 por não terem caminhos relevantes.
- 20.909 componentes com C8 positivo e 14.385 com C8 zero.

O perfil é o tuple completo de dimensões, arestas e histogramas de graus/rótulos. Não é tratado como certificado de isomorfismo.

## Resultados — sinal positivo

### Direção H={1,4}

As 15 classes elegíveis geram 49 aparições top-10. Apenas seis perfis estruturais contêm componentes que aparecem nos rankings:

| Perfil estrutural (linhas, colunas, arestas) | Multiplicidade com caminhos | Aparições top-10 | Top-1 |
|---|---:|---:|---:|
| (1.618, 1.230, 4.500) | 35 | 18 | 0 |
| (59.950, 49.281, 240.468) | 1 | 9 | 9 |
| (2.382, 1.791, 7.507) | 35 | 9 | 0 |
| (60.873, 41.870, 240.668) | 1 | 5 | 5 |
| (44.548, 32.215, 183.524) | 1 | 5 | 0 |
| (28.223, 22.560, 126.380) | 1 | 3 | 1 |

As duas coortes de multiplicidade 35 somam **27/49 (55,1%)** das aparições top-10. Nelas, 9 componentes de 35 aparecem no primeiro perfil (18 aparições; máximo de duas por raiz) e 9 de 35 no segundo (9 aparições). Os quatro perfis singleton somam as outras 22 aparições, mas concentram todas as 15 aparições top-1.

### Direção H={2,3}

As 15 classes elegíveis geram 65 aparições top-10. Sete perfis contêm componentes recorrentes:

| Perfil estrutural (linhas, colunas, arestas) | Multiplicidade com caminhos | Aparições top-10 | Top-1 |
|---|---:|---:|---:|
| (1.619, 1.124, 4.262) | 35 | 19 | 1 |
| (2.571, 1.720, 8.588) | 35 | 10 | 1 |
| (60.873, 41.870, 240.668) | 1 | 9 | 5 |
| (28.223, 22.560, 126.380) | 1 | 8 | 5 |
| (2.382, 1.791, 7.507) | 35 | 8 | 0 |
| (44.548, 32.215, 183.524) | 1 | 8 | 0 |
| (59.950, 49.281, 240.468) | 1 | 3 | 3 |

As três coortes de multiplicidade 35 somam **37/65 (56,9%)** das aparições top-10. Nos dois primeiros perfis, 10 de 35 componentes aparecem; no terceiro, 8 de 35. Os quatro perfis singleton somam 28 aparições e 13 das 15 aparições top-1.

## Estrutura em duas escalas

O resultado sugere uma decomposição descritiva em duas escalas:
1. **Liderança top-1:** dominada por componentes singleton de grande porte, com recorrência repetida da mesma raiz entre classes D8.
2. **Presença top-5/top-10:** contribuição expressiva de coortes estruturais repetidas de 35 componentes. A recorrência distribui-se por vários membros dessas coortes, em vez de ser produzida por uma única raiz.

Assim, a recorrência não é explicada exclusivamente pelos quatro componentes gigantes nem exclusivamente por famílias repetidas. Ambos contribuem, mas em posições diferentes do ranking.

## Termos negativos em módulo e estratos

O sinal negativo tem apenas três classes elegíveis por direção e permanece exploratório:
- H={1,4}: 21 aparições top-10 em três perfis, dois perfis de multiplicidade 35 (10 aparições cada) e um singleton (1).
- H={2,3}: 22 aparições em três perfis, um perfil de multiplicidade 35 (20 aparições) e dois singletons (1 cada).

O grupo de MI local positiva reproduz os perfis recorrentes positivos do grupo global; por ser subconjunto, não é replicação independente. O complemento de MI local nula tem zero classes elegíveis por falta de suporte comum.

## Conclusão AH.7.15

A recorrência positiva está distribuída entre perfis singleton e coortes repetidas de multiplicidade 35. As coortes repetidas respondem por pouco mais da metade das aparições top-10, enquanto os singletons concentram a maior parte das posições top-1. Essa distinção explica por que AH.7.13 encontrou raízes dominantes persistentes, mas também forte variação dos conjuntos top-10 entre classes.

O resultado é uma agregação de rankings truncados sobre um censo finito. Não demonstra que os perfis sejam classes de isomorfismo, que a repetição tenha causa topológica, nem que haja significância, IID, causalidade ou universalidade.


## Integração posterior — AH.7.16

A AH.7.16 certificou uma bijeção entre as 26 assinaturas estruturais 583-AB e as 26 classes exatas de isomorfismo 583-CU (22 coortes repetidas confirmadas por VF2 e quatro singletons 1-WL distintos). Portanto, os perfis usados nesta etapa podem ser reinterpretados, com essa prova adicional, como classes exatas de isomorfismo dos grafos bipartidos rotulados em F5. A ressalva original desta etapa permanece válida como regra metodológica: a igualdade de perfil, isoladamente, não era o certificado; a conclusão depende da bijeção auditada em AH.7.16.

## Retificação interpretativa — AH.7.17

A AH.7.17 demonstrou igualdade da matriz C8 30×2 em todos os membros de cada classe exata e confirmou que os membros escolhidos no top-10 são prefixos por raiz crescente. Consequentemente, as participações 55,1%/56,9% de aparições top-10 por coortes repetidas são artefatos do corte top-10 e do desempate, não participações das classes na informação mútua. Os resultados permanecem como descrição do ranking por raiz, mas não devem ser usados como contribuição de classe. A análise correta deve ponderar o escore comum por componente pela multiplicidade da classe, mantendo separadas contribuição por componente e contribuição total da classe.
