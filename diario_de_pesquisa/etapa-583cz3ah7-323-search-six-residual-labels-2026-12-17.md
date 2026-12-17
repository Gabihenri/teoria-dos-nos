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


## Resultado da execução CI

A execução GitHub Actions `50033329342` terminou com **success**. A busca determinística executou as 2.000 famílias previstas (semente 7323) e não encontrou testemunha com seis rótulos: `trial_of_first_witness=None`. A regressão do certificado AH.7.322 passou: **4 testes aprovados**.

Interpretação rigorosa: este resultado é apenas negativo para a amostra determinística especificada. Não prova que seis rótulos sejam impossíveis, não altera o limite superior sete e não demonstra que cinco seja máximo. O intervalo matemático permanece:
\[
5\leq \max |\mathcal M(C)|\leq7.
\]

[Execução CI](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50033329342).
