# Etapa AH.7.660-C15 — fingerprints de incidência e vizinhanças após deduplicação geométrica

**Data:** 01/01/2027  
**Estado:** Demonstrado computacionalmente; homologado por CI.  
**Verificador:** `verificadores/ah7660_c15_deduplicated_fingerprints_neighborhoods.py`  
**Workflow:** `53084366824` — sucesso.

## Objetivo

Reavaliar os fingerprints de vértices e as classes de vizinhança de hiperplanos das etapas AH.653–AH.655, agora tratando cada hiperplano geométrico distinto uma única vez, conforme a deduplicação exata estabelecida em AH.656 e auditada em AH.658.

## Resultados

A reconstrução mantém 126 vértices no arranjo transportado e 155 no padrão, com 67 vértices comuns. Após deduplicação há 56 hiperplanos geométricos transportados e 36 padrão.

- Os 67 vértices comuns têm fingerprints bilaterais distintos: 67 classes unitárias; maior classe de tamanho 1.
- No arranjo transportado, os 56 hiperplanos formam 19 vizinhanças completas distintas: histograma de tamanhos `{1: 18, 38: 1}`. Portanto, 38 hiperplanos pertencem a uma única classe não unitária.
- No arranjo padrão, os 36 hiperplanos formam 29 vizinhanças completas distintas: histograma `{1: 28, 8: 1}`. Portanto, 8 hiperplanos pertencem a uma única classe não unitária.
- O limite superior de permutações internas às classes de vizinhança, preservando apenas esses conjuntos de vizinhança, é
  `21088271936253356826163491275714995421184000000000`.

## Interpretação e ressalvas

A separação dos 67 vértices comuns pelos fingerprints recalculados é completa **para a assinatura definida no verificador**. Isso não prova, por si só, que qualquer automorfismo do arranjo completo seja trivial: a análise de permutações de hiperplanos é condicionada às vizinhanças nos conjuntos de vértices usados, e o limite calculado não é um grupo de automorfismos efetivamente realizado.

As classes não unitárias mostram que a incidência com os vértices não distingue individualmente todos os hiperplanos. O resultado corrige a leitura geométrica de AH.653–AH.655: aqueles cálculos eram feitos sobre registros de equações, enquanto AH.660 trabalha com hiperplanos geométricos deduplicados.

Não se infere equivalência ou não-equivalência topológica global, nem se reivindica classificação completa de automorfismos.

## Verificação

A CI `53084366824` terminou com sucesso. O log confirma as contagens, os histogramas, as verificações de consistência das multiplicidades e a mensagem final `PASS`.

