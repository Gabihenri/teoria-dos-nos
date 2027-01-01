# AH.7.558-C15 — covariância dos estabilizadores sob o transporte M2–M3

**Data:** 31/12/2026

## Objetivo

Verificar se a equivalência integral entre os pares distinguidos \((H_{M2},a_{M2})\) e \((H_{M3},a_{M3})\) transporta os estabilizadores recalculados após a saturação da base de M3.

## Identificação das bases

A matriz unimodular \(P\) de AH.552 satisfaz \(PH_{M2}=H_{M3}P\) e \(Pa_{M2}=a_{M3}\). A base corrigida de M3 é exatamente a imagem pela matriz \(P\) da base de M2. Portanto, as coordenadas \((m,n)\) de um vetor no reticulado são preservadas pelo transporte, não apenas a cardinalidade abstrata do subgrupo.

## Verificação

O verificador `verificadores/ah7558_c15_stabilizer_transport_m2_m3.py` enumera as 64 tuplas admissíveis de M2, aplica o transporte de AH.553, recalcula os estabilizadores em ambas as bases e exige igualdade dos subconjuntos de \(\mathbb F_2^2\). Confere também a distribuição por tamanho: 24 subgrupos triviais, 36 de ordem 2 e 4 de ordem 4.

A validação automatizada depende da CI AH.558. As identidades de transporte dos dados de apresentação são testadas pelo verificador AH.553, que é importado diretamente.

## Resultado e escopo

A igualdade dos padrões coordenados, se confirmada pela CI, estabelece a covariância dos estabilizadores dentro do ansatz finito implementado. Não classifica todas as extensões centrais, não identifica esses parâmetros com classes de \(H^2\), e não determina a classe de Whitehead.

## Próximo passo

Auditar em conjunto os resultados AH.553–558 e a publicação pública, corrigindo qualquer tabela histórica que ainda dependa da antiga base não saturada de M3.
