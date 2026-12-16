# Etapa 583-CZ.3-AH.7.46 — núcleos e transversais mínimos dos sextuplos significativos

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — interseções e transversais mínimos enumerados exaustivamente, cinco testes sintéticos aprovados, CI verde e artefato conferido por SHA-256.

## Motivação

A AH.7.45 mostrou que os sextuplos acima de 0,1 bit compartilham P20 e P24 em ambas as holonomias, enquanto nenhum elemento aparece em todos os sextuplos acima de 0,01 bit. Esta etapa transforma a observação em um problema combinatório exato: calcular interseções e conjuntos de transversalização de cardinalidade mínima.

## Objetivos

1. Calcular a interseção de todas as combinações significativas em cada holonomia e na união das holonomias, para limiares 0,01 e 0,1 bit.
2. Encontrar todos os conjuntos de cardinalidade mínima que intersectam cada sextuplo significativo (transversais/hitting sets mínimos).
3. Comparar a cardinalidade mínima e a multiplicidade das soluções entre {1,4}, {2,3} e a união.
4. Verificar se P20 e P24 são, individualmente, transversais de cardinalidade um no limiar de 0,1 bit.
5. Identificar a diferença de complexidade combinatória entre limiares: núcleo comum versus conjunto transversal mínimo.
6. Validar as listas de sextuplos com o extrato AH.7.35 de SHA conhecido, já reconciliado em AH.7.45.

## Método e controles

O universo candidato é o conjunto de treze classes ativas. Para cada família de sextuplos, será calculada a interseção global e enumeradas combinações candidatas em ordem crescente de cardinalidade até encontrar o primeiro tamanho que intersecta todos os sextuplos. Serão reportadas todas as soluções desse tamanho, não apenas uma. A família combinada usa a união deduplicada dos sextuplos das duas holonomias.

## Critério de conclusão

Homologação somente após conferência do hash do extrato, reconciliação das cardinalidades das famílias, enumeração exaustiva das combinações candidatas, testes sintéticos de transversalização/interseção, CI verde e artefato baixado/conferido por SHA-256.

## Limites interpretativos

Um transversal mínimo é uma propriedade combinatória da família finita de sextuplos selecionados por limiar. Não é um conjunto causal, um núcleo topológico invariante, nem evidência de que uma classe individual produza a interação.


## Resultados

### Limiar 0,01 bit

| Família | Interseção global | Cardinalidade transversal mínima | Número de soluções |
|---|---|---:|---:|
| {1,4} | vazia | 2 | 3 |
| {2,3} | vazia | 3 | 31 |
| União | vazia | 3 | 20 |

Para {1,4}, os três transversais mínimos são {P05,P13}, {P11,P13} e {P13,P18}. Portanto, P13 aparece em todas as soluções mínimas desse lado, embora não pertença a todos os sextuplos significativos.

Para {2,3}, são necessários pelo menos três rótulos para atingir todos os 45 sextuplos significativos. Existem 31 soluções mínimas distintas. Na união das holonomias, o mínimo também é três, com 20 soluções.

### Limiar 0,1 bit

| Família | Interseção global | Cardinalidade transversal mínima | Número de soluções |
|---|---|---:|---:|
| {1,4} | {P20,P24} | 1 | 2 |
| {2,3} | {P20,P24} | 1 | 2 |
| União | {P20,P24} | 1 | 2 |

P20 e P24 aparecem em todos os sextuplos acima de 0,1 bit. Cada um, isoladamente, é um transversal de cardinalidade um. Não existe outro transversal unitário.

## Interpretação

A mudança de limiar altera a estrutura combinatória de forma nítida. Acima de 0,1 bit, a família possui um núcleo comum de duas classes, e qualquer uma delas cobre todos os sextuplos. Acima de 0,01 bit, a interseção global desaparece: a cobertura mínima cresce para dois elementos em {1,4} e três em {2,3} e na união.

P13 é obrigatório nos três transversais mínimos de {1,4} no limiar inferior, mas deixa de ser uma solução unitária ou universal. Isso liga a concentração observada em AH.7.45 a uma propriedade de cobertura, sem sugerir causalidade.

## Conclusão científica

**Conclusão AH.7.46:** no limiar de 0,1 bit, {P20,P24} é exatamente a interseção global dos sextuplos significativos, e cada classe é, por si só, um transversal mínimo. No limiar de 0,01 bit, não há classe comum a todos os sextuplos; o transversal mínimo tem cardinalidade 2 em {1,4} e 3 em {2,3} e na união. A família mais ampla exige, portanto, cobertura combinatória mais complexa e deixa de possuir um núcleo universal.

Os transversais são propriedades exatas das famílias finitas selecionadas por limiar, não invariantes topológicos, explicações causais ou resultados estatísticos.

## Implementação, CI e integridade

- Fonte: `dados/ah735-significant-sextuple-manifest.json`.
- SHA-256 do extrato: `c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595`.
- Script: `scripts/analyze_stage583cz3ah7_46_minimum_transversals.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_46_minimum_transversals.py` — cinco controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-46.yml`.
- CI: [49936623097 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49936623097).
- Commit da execução: `b80fa1133146c21c0f826efb20b1bf67506e6b61`.
- Artefato: 17062424151, `borromean-stage583cz3ah7-46-minimum-transversals`.
- SHA-256 ZIP: `5b1c51ebdb19fc0e8fe2f24c6fd400ae322d9bed15bd0a442a008eef51401318`.
- SHA-256 JSON: `5b1c51ebdb19fc0e8fe2f24c6fd400ae322d9bed15bd0a442a008eef51401318`.
- JSON baixado, reaberto e conferido com o arquivo interno `.sha256`.
