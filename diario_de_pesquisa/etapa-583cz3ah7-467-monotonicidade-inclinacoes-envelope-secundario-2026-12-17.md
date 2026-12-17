# Etapa 583-CZ.3-AH.7.467 — monotonicidade das inclinações do envelope secundário

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Objetivo

Estabelecer uma propriedade estrutural que permita auditar independentemente os eventos secundários calculados na AH.466.

## Resultado matemático

Para o envelope inferior finito (f(\delta)=\min_i(b_i+m_i\delta)), se uma reta de inclinação (m_i) é ativa em `delta_1` e outra de inclinação (m_j) é ativa em `delta_2 > delta_1`, então (m_i\ge m_j). Portanto, as inclinações das retas ativas são não crescentes ao longo do parâmetro.

A demonstração compara as duas desigualdades de minimalidade nos dois pontos e conclui
[
(m_i-m_j)(\delta_2-\delta_1)\ge0.
]

Consequência: se existem (r) inclinações distintas candidatas, o envelope pode ter no máximo (r-1) mudanças estritas de inclinação, depois de remover retas idênticas e dominadas.

## Relação com AH.466

Em cada lado do ponto crítico primário, a família de MSTs é fixa. O escore secundário de cada árvore é uma função afim. Assim, os eventos da AH.466 devem respeitar a monotonicidade das inclinações ativas. A verificação computacional dessa consequência será feita após a conclusão da CI e a inspeção do artefato AH.466.

## Estado epistemológico

- **Demonstrado:** lema geral sobre envelopes inferiores finitos de retas.
- **A verificar computacionalmente:** aplicação a todos os lados primários das 18 perturbações da instância.
- **Não afirmado:** qualquer consequência topológica sobre nós ou enlaces.

## Homologação

O argumento matemático está registrado; a etapa computacional permanece pendente da AH.466 e de sua própria auditoria.
