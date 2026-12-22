# AH.7.706 — cobertura das testemunhas de separação SAT

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Verificar que cada par de tetraedros classificado como disjunto e certificado possui uma testemunha SAT explícita, com eixo racional e margem positiva, e que essa testemunha pode ser recalculada a partir das coordenadas originais.

## Implementação

Adicionada `SeparationWitnessCoverage` e `audit_separation_witness_coverage` em `scripts/audit_join_ball_pair_inventory.py`.

A auditoria reconstrói os dois complexos, refaz o inventário dos pares e, para cada registro:
- ignora pares não disjuntos ou ainda não certificados;
- exige eixo e margem armazenados;
- recalcula as projeções dos quatro vértices de cada tetraedro;
- exige margem estritamente positiva;
- exige igualdade exata entre a margem calculada e a declarada.

O agregador `audit_join_ball_geometric_realization` agora inclui a cobertura das testemunhas como obrigação separada. O campo `certified_embedded_3ball` depende também dessa cobertura.

## Testes

Adicionados testes para:
- cobertura de testemunhas em todos os pares disjuntos certificados;
- existência de eixo e margem positiva;
- integração da cobertura ao auditor geométrico agregado.

Workflow de CI atualizado.

## Limites

A auditoria confirma que cada testemunha armazenada é válida e reproduzível; não substitui a demonstração da completude do conjunto de eixos SAT nem a correção do teste baricêntrico. Também não prova por si só que a união dos tetraedros é uma 3-bola embutida ou que existe isotopia ambiente R1. G2 permanece não homologada.

## CI

CI Verify oriented tangle transcription, execução 51075683094, job 157707390713: Ran 191 tests in 50.378s, OK, conclusão success.
