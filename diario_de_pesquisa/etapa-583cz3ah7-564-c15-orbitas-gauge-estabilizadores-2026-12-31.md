# AH.7.564-C15 — auditoria de órbitas de gauge e estabilizadores

**Data:** 31/12/2026

## Objetivo

Retomar as órbitas de gauge computadas em AH.532 e confrontá-las com a recomputação de estabilizadores baseada nos kernels saturados corrigidos de AH.556–557. A finalidade é verificar que as contagens de órbitas e estabilizadores continuam coerentes após as correções M2–M3.

## Método

A cadeia executa o verificador de órbitas de AH.532, seguido das recomputações AH.557 e do transporte de estabilizadores AH.558. Assim, não se introduz uma nova definição de ação: reutiliza-se a implementação auditada e verifica-se sua compatibilidade com os dados corrigidos.

## Limites

As órbitas e estabilizadores são os da ação de gauge implementada sobre os parâmetros admissíveis do ansatz finito de classe dois. Não devem ser identificados automaticamente com classes de `H²`, nem interpretados como classificação de todas as extensões centrais. A classe de Whitehead permanece aberta.

## Homologação

Pendente da CI AH.564.
