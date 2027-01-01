# AH.7.825-C15 — testemunhas explícitas de seções integrais D8

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

A AH.824 descartou a fibra particular da reflexão X de AH.802,
mas não refutou a existência de seções D8 em outras escolhas
dos blocos livres. A AH.799 já havia encontrado 1024 pares
em uma janela integral limitada. Esta etapa extrai e registra
uma testemunha explícita por modelo, verificando diretamente
todas as relações.

## Método

Para M2/M3, k=1, enumerar os geradores do quociente D8,
os levantamentos individuais com U∈GL(2,Z), entradas em
[-2,2], e twists τ∈F₂⁶. Filtrar primeiro R⁴=1 e S²=1 e,
depois, verificar SRSR=1. Registrar U_r,U_s,τ_r,τ_s e
testar as três relações por igualdade exata das aplicações
nos geradores integrais do grupo auxiliar.

## Limites

Uma testemunha exata prova existência de seção para cada
modelo auxiliar M2/M3, k=1. A busca limitada não classifica
todas as seções nem fornece contagem global. Não identifica
os modelos com a colagem original C15 e não determina Wh(C15).
