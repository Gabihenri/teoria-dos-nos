# Etapa 583-CZ.3-AH.7.38 — perfis estruturais e paisagem local de sexta ordem

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 22 classes positivas reconciliadas com assinaturas exatas, 15 classes inseríveis e seis removíveis comparadas, cinco testes sintéticos aprovados, CI verde e artefato conferido por SHA-256.

## Motivação e método

A AH.7.37 mostrou que Q*=P04–P05–P11–P18–P20–P24 é um máximo local estrito para |I6(P13;11111111)| nas duas holonomias. P25 e P17 são as classes externas mais influentes quando inseridas; retirar P04, P20 ou P24 tem efeito médio maior que retirar P05, P11 ou P18.

Nesta etapa, os 22 perfis positivos foram reconciliados com as assinaturas exatas 583-AB/583-CU e as matrizes C8 certificadas em AH.7.17. Foram comparados multiplicidade, C8_total por componente, MI local, suporte da matriz D8×holonomia, massas por holonomia, concentração da palavra `11111111`, entropias e invariantes da assinatura (linhas, colunas, arestas e histogramas de graus/coeficientes). As associações com a média de |I6| foram calculadas descritivamente sobre as 15 classes inseríveis. Pearson e Spearman são apenas resumos de associação; não foram calculados p-valores nem alegada inferência.

## Perfis das classes de maior influência

| Classe | Tipo / multiplicidade | C8 por componente | MI local (bits) | Suporte D8×H | Arestas da assinatura |
|---|---|---:|---:|---:|---:|
| P25 | CU-cohort-21 / 35 | 152.886.472 | 0,00007848 | 7 | 7.507 |
| P17 | CU-cohort-19 / 35 | 96.078.570 | 0,00003915 | 5 | 4.500 |
| P04 | singleton / 1 | 18.451.760.024 | 0,00026827 | 30 | 126.380 |
| P20 | singleton / 1 | 18.804.173.848 | 0,00039126 | 30 | 183.524 |
| P24 | singleton / 1 | 19.156.096.300 | 0,00050487 | 30 | 240.668 |
| P05 | CU-cohort / 35 | 791.906.547 | 0,00002510 | 7 | 6.576 |
| P11 | CU-cohort / 35 | 798.564.022 | 0,00002906 | 7 | 8.588 |
| P18 | CU-cohort / 35 | 785.227.708 | 0,00001820 | 7 | 4.564 |

P25 e P17 são as classes inseríveis com maior efeito médio, apesar de apresentarem MI local pequeno. P25 concentra quase toda a sua massa na palavra `11111111` (compartilhamento 0,99897 em {1,4} e 0,99955 em {2,3}); P17 não tem massa nessa palavra (compartilhamento zero) e, ainda assim, é a segunda classe inserível mais influente. Logo, a influência de P17 não pode ser explicada por sua própria contagem na palavra-alvo; a mudança atua através da recomputação das marginais globais e da estrutura da função R.

P04, P20 e P24 são classes singleton com suporte em todas as 30 palavras por holonomia e MI local maior que P25/P17. A diferença entre classes repetidas e singleton, portanto, é uma distinção estrutural relevante, mas não basta isoladamente para prever a influência.

## Associações descritivas entre estrutura e efeito local

Para a média de |I6| nas seis substituições de cada classe inserida, os coeficientes de associação foram:

| Descritor | {1,4}: Pearson | {1,4}: Spearman | {2,3}: Pearson | {2,3}: Spearman |
|---|---:|---:|---:|---:|
| C8_total por componente | 0,991 | 0,979 | 0,989 | 0,712 |
| Arestas da assinatura | 0,871 | 0,983 | 0,879 | 0,725 |
| Suporte D8×H | 0,725 | 0,877 | 0,736 | 0,879 |
| MI local | 0,141 | 0,777 | 0,163 | 0,778 |
| Multiplicidade | -0,471 | -0,751 | -0,481 | -0,733 |
| Compartilhamento de `11111111` | 0,898 | 0,433 | 0,906 | 0,434 |

Os sinais sugerem que tamanho/massa C8, dimensão das assinaturas e suporte da matriz acompanham parte da hierarquia dos efeitos locais, mas as magnitudes e as ordens mudam entre holonomias. O MI local apresenta correlação linear fraca (Pearson 0,14–0,16), apesar de correlação de postos mais alta (Spearman cerca de 0,78); portanto, não há relação linear simples. O compartilhamento da palavra-alvo também não ordena bem os efeitos por postos, reforçando que a influência não é apenas concentração local em `11111111`.

A multiplicidade tem associação negativa nesta amostra, mas esse coeficiente não deve ser interpretado como efeito independente: multiplicidade, C8_total, suporte e invariantes de assinatura estão correlacionados entre si. A amostra contém apenas 15 perfis inseríveis e foi selecionada pela vizinhança do sextuplo extremo.

## Classes retiradas

As médias de |I6| para as seis classes retiradas mantêm a ordem observada na AH.7.37: P04, P20 e P24 apresentam os maiores efeitos médios (aproximadamente 0,0029–0,0031 bit), enquanto P05, P11 e P18 ficam em torno de 0,0010–0,0011 bit. O primeiro grupo é formado por singletons de grande C8_total e suporte 30; o segundo, por classes repetidas de multiplicidade 35 e suporte 7. Essa coincidência estrutural é descritiva, não uma explicação causal.

## Conclusão científica

**Conclusão AH.7.38:** a paisagem local da sexta ordem está associada a diferenças estruturais das classes exatas. P25 e P17 são as classes inseríveis mais influentes; ambas são coortes repetidas, com C8_total elevado em relação às demais classes inseríveis, embora tenham MI local pequeno. P25 concentra fortemente a palavra-alvo, enquanto P17 não a contém, o que demonstra que a influência de inserção não se reduz à contagem local da testemunha. C8_total, tamanho da assinatura e suporte exibem associações descritivas fortes, mas os descritores são colineares e a amostra é pequena.

P04/P20/P24, as classes cuja retirada mais perturba a testemunha, são singletons com matrizes de suporte completo; P05/P11/P18 são classes repetidas de suporte menor. O padrão é compatível nas duas holonomias, mas os coeficientes não são idênticos.

Não há base para inferir causalidade, significância estatística, invariância por isotopia ou universalidade. A etapa identifica associações dentro de 15 classes inseríveis e seis classes removíveis numa vizinhança finita específica.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_38_structural_profiles_vs_local_landscape.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_38_structural_profiles_vs_local_landscape.py` — cinco controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-38.yml`.
- CI: [49931016198 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49931016198).
- Commit da execução final: `5a5607f39e3f038cb9a49f8f073d91b3c132a228`.
- Artefato: 17059357750, `borromean-stage583cz3ah7-38-structural-profiles-local-landscape`.
- SHA-256 ZIP: `ceb3437178e2e791f6ec23b6a90de6213ac86af4f346f85f5f4c6cf5ae6216c2`.
- SHA-256 JSON: `d7198b7a45a6b33a2494b8b84681dd11883be9b293d50ae88e770c0f4c348124`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.
