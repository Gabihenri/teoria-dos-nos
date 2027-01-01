# AH.7.666-C15 — estabilidade da separação direcional sob isometrias do cubo

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7666_c15_direction_separation_cube_isometries.py`  
**CI:** `53086356894` — sucesso.

## Objetivo

Testar a estabilidade da disjunção entre os conjuntos de direções normais dos hiperplanos excluídos, sob todas as isometrias do cubo representadas por matrizes de permutação com sinais.

## Método

Foram enumeradas as (4!\,2^4=384) matrizes de permutação assinada em dimensão quatro. Cada matriz foi aplicada simultaneamente às normais das duas famílias. As direções foram renormalizadas pela primeira coordenada não nula, usando aritmética racional exata.

## Resultados

- 384 transformações verificadas.
- A família transportada mantém 5 direções distintas.
- A família padrão mantém 2 direções distintas.
- A interseção entre os conjuntos de direções permanece vazia em todas as 384 transformações.
- O verificador terminou com PASS e CI success.

## Interpretação e limites

A disjunção direcional observada em AH.665 não depende da escolha de coordenadas dentro da classe de isometrias do cubo formada por permutações e reflexões de eixos. Isso é uma invariância finita sob o grupo de isometrias do hipercubo; não cobre transformações afins gerais, deformações não lineares nem mudança arbitrária do domínio. Como a mesma transformação invertível é aplicada às duas famílias, a preservação da disjunção também é compatível com a invariância matemática esperada de uma ação bijetiva sobre direções.

**Conclusão:** AH.666-C15 homologada computacionalmente, com escopo explícito às 384 isometrias assinadas do cubo.
