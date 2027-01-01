# AH.7.550-C15 — equivalência integral entre os modelos M1, M2 e M3

**Data:** 31/12/2026

## Objetivo

Investigar se as apresentações M1, M2 e M3 são conjugadas por matrizes integrais unimodulares que também transportem o vetor distinguido a. A comparação é um diagnóstico de equivalência de pares (H,a), não uma classificação de extensões centrais.

## Critérios

Uma matriz P em GL(4,Z) fornece equivalência orientada entre (H1,a1) e (H2,a2) quando P H1 = H2 P e P a1 = a2. A existência de tal P é uma testemunha conclusiva. Em contrapartida, a ausência de testemunha numa busca limitada não prova não-isomorfismo.

O verificador calcula exatamente:
- polinômios característicos de H;
- formas normais de Smith de H-I e H+I;
- dimensão do espaço racional de intertwiners que transportam a para a';
- busca limitada por testemunhas unimodulares, somente quando a dimensão permite uma enumeração pequena.

## Verificador

Arquivo: verificadores/ah7550_c15_integral_model_equivalence.py. A aritmética usa SymPy sobre inteiros e racionais. O workflow instala SymPy e executa o diagnóstico.

## Classificação e limites

- Os invariantes calculados são necessários para a equivalência integral considerada.
- Uma matriz P com determinante ±1 que satisfaça as duas identidades é uma prova construtiva de equivalência.
- Uma busca limitada sem testemunha é inconclusiva e não será registrada como prova de distinção.
- Mesmo uma equivalência de pares (H,a) não identifica automaticamente os dados centrais (c,b,q), não classifica extensões e não determina a classe de Whitehead.

## Próximo passo

AH.551 deverá aprofundar os pares para os quais os invariantes necessários coincidam, buscando uma decisão integral exata ou mantendo explicitamente o caso em aberto.
