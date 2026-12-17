# Etapa 583-CZ.3-AH.7.47 — dualidade exata dos blockers das famílias de sextuplos

**Data:** 16/12/2026  
**Estado:** IMPLEMENTAÇÃO E CÁLCULO PRELIMINAR CONCLUÍDOS; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Motivação

A AH.7.46 determinou os transversais de cardinalidade mínima das famílias selecionadas pelos limiares 0,01 e 0,1 bit. A cardinalidade mínima, porém, não descreve toda a estrutura de cobertura: existem transversais inclusionais mínimos de tamanhos maiores. Esta etapa calcula o blocker completo de cada hipergrafo e testa a involutividade da operação.

## Definições

Para uma família finita de arestas não vazias \(H\) sobre o universo de classes ativas, o blocker \(b(H)\) é a família de todos os conjuntos transversalmente mínimos por inclusão: cada elemento de \(b(H)\) intersecta toda aresta de \(H\), e nenhum subconjunto próprio continua tendo essa propriedade.

Como as famílias de entrada são uniformes (sextuplos distintos), são clutters. A identidade de blocker dualidade a testar é \(b(b(H))=H\). A verificação é feita como igualdade de famílias, não apenas de cardinalidades.

## Método e controles

- Universo fixo: 13 classes ativas provenientes do manifesto AH.7.35.
- Entrada: manifesto AH.7.35, cuja proveniência é protegida por SHA-256.
- Enumeração exaustiva dos subconjuntos não vazios do universo (\(2^{13}-1\) candidatos).
- Um candidato é retido quando intersecta todas as arestas e nenhum transversal já retido está contido nele.
- Duplicatas de arestas são removidas antes da enumeração.
- Para cada família, calcula-se \(b(H)\), depois \(b(b(H))\), comparando exatamente a família recuperada com a original.
- Famílias examinadas: {1,4}, {2,3} e união deduplicada, em ambos os limiares.

## Resultados preliminares

| Limiar | Família | Arestas | Blockers inclusionais mínimos | Distribuição por cardinalidade |
|---|---|---:|---:|---|
| 0,01 bit | {1,4} | 48 | 126 | 2: 3; 3: 9; 4: 39; 5: 52; 6: 23 |
| 0,01 bit | {2,3} | 45 | 98 | 3: 31; 4: 37; 5: 19; 6: 11 |
| 0,01 bit | união | 52 | 153 | 3: 20; 4: 49; 5: 61; 6: 23 |
| 0,1 bit | {1,4} | 8 | 21 | 1: 2; 2: 7; 4: 12 |
| 0,1 bit | {2,3} | 2 | 18 | 1: 2; 2: 16 |
| 0,1 bit | união | 8 | 21 | 1: 2; 2: 7; 4: 12 |

A união no limiar 0,01 contém 52 sextuplos distintos após deduplicação (não 49); a cardinalidade foi conferida diretamente a partir das duas listas do manifesto.

A enumeração independente realizada durante a preparação confirmou \(b(b(H))=H\) para as seis famílias, comparando os conjuntos completos de arestas. A implementação reprodutível e os seis controles sintéticos estão versionados, mas a homologação permanece condicionada à execução da CI e à conferência do artefato.

## Leitura matemática

1. A cardinalidade mínima de AH.7.46 é apenas a camada inferior do blocker: em {1,4} a 0,01 bit, por exemplo, existem 126 transversais inclusionais mínimos, mas apenas três têm cardinalidade mínima 2.
2. A união a 0,01 bit exige transversal mínimo de cardinalidade 3 (AH.7.46) e possui 153 blockers inclusionais mínimos. A distribuição concentra-se nas cardinalidades 4 e 5.
3. No limiar 0,1 bit, as duas famílias individuais e a união compartilham os mesmos oito sextuplos distintos; por isso seus blockers coincidem, com 21 elementos.
4. A dualidade \(b(b(H))=H\) é uma propriedade combinatória exata dessas famílias finitas, não um invariante topológico nem uma explicação causal do fenômeno algébrico subjacente.

## Implementação

- Manifesto: `dados/ah735-significant-sextuple-manifest.json`.
- Verificador: `scripts/analyze_stage583cz3ah7_47_blocker_duality.py`.
- Testes sintéticos: `scripts/tests/test_stage583cz3ah7_47_blocker_duality.py` (seis controles).
- Workflow: `.github/workflows/verify-stage583cz3ah7-47.yml`.
- SHA-256 do manifesto: `c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595`.
- Acompanhamento CI: o conector não retornou execuções associadas aos commits de ativação; não declarar homologação até que a execução seja observada e o artefato seja reaberto e conferido.
