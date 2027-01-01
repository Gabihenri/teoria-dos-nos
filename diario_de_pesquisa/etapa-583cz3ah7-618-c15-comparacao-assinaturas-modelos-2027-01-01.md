# AH.7.618-C15 — comparação de assinaturas finitas entre modelos

**Data:** 01/01/2027  
**Estado:** implementação registrada; CI pendente.

## Objetivo

Comparar os perfis das classes de suporte dos modelos finitos M1, M2 e M3, sem confundir igualdade de perfil com equivalência topológica.

## Fingerprint por classe

Cada classe recebe uma assinatura racional composta por:
- número de segmentos;
- número de componentes da união finita;
- multiconjunto dos comprimentos das componentes;
- multiconjunto dos comprimentos das lacunas estritas;
- multiconjunto dos comprimentos dos segmentos.

O fingerprint do modelo é o multiconjunto ordenado das assinaturas das suas classes, junto com o total de segmentos e de classes. As comparações são exatas em \(\mathbb Q\).

## Interpretação

A igualdade de fingerprints indica apenas que esses dados finitos coincidem. Uma diferença identifica uma distinção combinatória/metricamente observável na enumeração adotada, mas não constitui isoladamente prova de não-isomorfismo dos espaços quocientes. Analogamente, fingerprints iguais não provam equivalência topológica.

## Critério

O workflow deve calcular todos os fingerprints e executar as comparações par a par, sem exigir artificialmente que os três modelos sejam iguais ou diferentes.

## Limites

A auditoria não prova completude da enumeração de arestas no toro, nem classifica os espaços quocientes por invariantes topológicos completos.
