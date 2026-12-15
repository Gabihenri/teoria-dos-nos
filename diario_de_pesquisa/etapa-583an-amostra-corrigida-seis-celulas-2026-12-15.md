# Etapa 583-AN — amostra corrigida para seis células

**Data:** 15/12/2026  
**CI:** [execução 49669002586](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49669002586), sucesso.  
**Artefato:** `borromean-stage583an-corrected-six-cell-sample`, ID `16938109835`.

## Método corrigido

Para (s=\operatorname{red}(pr)), foi calculado literalmente
[
q=\operatorname{red}(s^{-1}w)
]
com o redutor livre, sem aproximação por prefixos de (s^{-1}). Um controle sintético positivo construiu (w=\operatorname{red}(prq)) com (p,r,q\in D_2) e recuperou exatamente (q).

## Resultados

Para cada alvo, 32 valores determinísticos de (p) foram combinados com todos os 1.258.837 valores de (r), totalizando 40.282.784 pares por alvo.

| Alvo | Complementos de comprimento ≤32 | Acertos exatos em D₂ |
|---|---:|---:|
| 0 | 656 | 0 |
| 1 | 656 | 0 |
| 2 | 656 | 0 |

Tempo por alvo: 11,4666 s; 11,4328 s; 11,5474 s.

## Interpretação e limites

A amostra corrigida não encontrou (q\in D_2), mas cobre somente 32 escolhas de (p), embora percorra todos os (r) para cada uma. Não decide pertinência em (C^6) nem no fecho normal completo. O resultado anterior de 583-AG foi produzido por uma rotina de complemento com orientação de cancelamento incorreta e deve ser considerado supersedido.
