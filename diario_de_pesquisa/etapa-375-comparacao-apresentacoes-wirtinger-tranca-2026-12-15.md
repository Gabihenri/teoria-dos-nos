# Etapa 375 — Comparação direta das apresentações de Wirtinger e de trança — 15/12/2026

## Objetivo

Testar a identificação direta \(x_i\mapsto m_i\) comparando as relações da apresentação do fecho da trança (Etapa 373) com as três relações de Wirtinger (Etapa 329).

## Método

Para cada relator candidato \(r_i=x_i^{-1}\beta(x_i)\), calculamos sua redução cíclica e comparamos com cada relator de Wirtinger \(R_j\), admitindo inversão e conjugação livre. Duas palavras reduzidas são conjugadas no grupo livre se, e somente se, suas reduções cíclicas coincidem até rotação cíclica; incluímos também as inversas.

O teste é exato e reprodutível. Não é um algoritmo para decidir igualdade de fechos normais.

## Interpretação

Se todos os relatores candidatos coincidissem dessa maneira com relatores de Wirtinger, teríamos uma correspondência direta simples. Se não coincidirem, isso apenas elimina esse tipo específico de identificação relator a relator. Os dois sistemas ainda podem definir o mesmo subgrupo normal por produtos conjugados dos relatores, ou admitir uma mudança de Nielsen.

## Limitações

- O teste não decide igualdade dos fechos normais.
- Não procura isomorfismos gerais nem mudanças de Nielsen.
- Não compara a longitude do eixo com a palavra \(h\).
- A comparação de ações externas deve ser feita depois de estabelecer um mapa de apresentação validado.

## Reprodutibilidade

- Script: `scripts/borromean_stage375_relator_presentation_comparison.py`
- Certificado: `certificados/borromean_stage375_relator_presentation_comparison.json`
- Workflow: `.github/workflows/borromean-stage375.yml`

**Classificação:** teste exato da identificação direta entre geradores; não equivale a prova de isomorfismo ou não isomorfismo dos grupos.

## Resultado computado

Sob a identificação direta \(x_i\mapsto m_i\), nenhum dos três relatores candidatos é conjugado livremente a um dos relatores \(R_1,R_2,R_3\) ou à sua inversa. Os comprimentos cíclicos reduzidos são:
- candidato: \(16,10,26\);
- Wirtinger: \(10,10,10\).

Portanto, a correspondência relator-a-relator simples falha. Isso não implica que os fechos normais sejam diferentes: um sistema de relatores pode ser substituído por produtos conjugados de outros sem alterar o grupo apresentado. O resultado apenas elimina a identificação direta mais rígida.

## Verificação CI

A execução [49505727197](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49505727197) terminou com `success`. O script recalculou as classes de conjugação cíclica a partir dos certificados das Etapas 329 e 373 e reproduziu o certificado versionado sem diferenças.
