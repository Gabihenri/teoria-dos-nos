# Etapa 583-CZ.3-AH.7.351 — patch local de Reidemeister II

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`.  
**Continuidade:** AH.7.348–350.

## Objetivo

Formalizar R2 em um disco com quatro terminais rotulados. Dois arcos A e B cruzam duas vezes, X e Y. A decoração alterna: A passa sobre B em X; B passa sobre A em Y.

## Verificações

O verificador confirma:
- os quatro terminais permanecem fixos;
- os dois arcos continuam distintos;
- o emparelhamento A0–A1 e B0–B1 é preservado;
- o número de cruzamentos muda de 0 para 2;
- a remoção após inserção restaura exatamente o patch inicial;
- a configuração sobre/baixo é alternada nos dois cruzamentos.

## Interpretação e limites

Este é um modelo canônico local do bigon de Reidemeister II. O programa verifica a combinatória do tangle e a inversibilidade desta codificação específica. Não reconhece bigons em mapas arbitrários, não cola automaticamente o patch a um mapa global e não prova equivalência de diagramas gerais. A interpretação topológica é a isotopia local padrão de R2.

R3 permanece não implementado. A relação entre os conjuntos da trilha AH e diagramas de nós também permanece aberta.

## Arquivos

- `scripts/verify_stage583cz3ah7_351_reidemeister_ii_patch.py`
- `scripts/tests/test_stage583cz3ah7_351_reidemeister_ii_patch.py`
- `.github/workflows/verify-stage583cz3ah7-351.yml`

**Estado:** CI pendente.
