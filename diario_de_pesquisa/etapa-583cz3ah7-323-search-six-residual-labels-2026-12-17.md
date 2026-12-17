# Etapa 583-CZ.3-AH.7.323 — busca por seis rótulos residuais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base matemática:** AH.7.320–AH.7.322.

## Objetivo

Investigar se uma única componente essencial pode realizar seis rótulos residuais distintos quando o gerador redundante tem cardinalidade três.

O limite universal conhecido permanece:
\[
|\mathcal M(C)|\leq 2^3-1=7.
\]
A AH.7.322 fornece a construção inferior cinco. O alvo desta etapa é seis, sem assumir que a busca limitada determine impossibilidade.

## Protocolo computacional

O script `scripts/verify_stage583cz3ah7_323_six_labels_search.py` reutiliza a enumeração exata de fibras, fatias externas, coberturas, vértices essenciais e componentes. A busca amostra 2.000 famílias de dez subconjuntos não vazios de um universo de dez elementos, com semente fixa 7323, e exige pelo menos seis rótulos distintos numa mesma componente. Mantém os filtros estruturais da etapa anterior: união total, grafo de sobreposição conexo, alguma interseção de tamanho pelo menos dois e gerador redundante de tamanho três.

A CI também executa novamente os testes do certificado exato de cinco rótulos da AH.7.322, preservando a testemunha anterior como regressão.

## Critério de interpretação

- Se encontrar testemunha: congelar os dados e produzir verificador exato independente antes de declarar resultado matemático.
- Se não encontrar: registrar somente ausência de testemunha nesse orçamento determinístico. Não inferir impossibilidade, maximalidade cinco ou limite melhor que sete.

## Estado

**Em investigação.** A existência de seis ou sete rótulos permanece aberta até prova ou testemunha certificada. A conjectura principal e (P\geq D) continuam abertas.

