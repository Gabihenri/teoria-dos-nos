# Etapa 583-AO — índice corrigido por prefixos

**Data:** 15/12/2026  
**CI:** [execução 49669609846](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49669609846), sucesso.  
**Artefato:** `borromean-stage583ao-corrected-prefix-index`, ID `16940972540`.

## Identidade usada

Com (s=\operatorname{red}(pr)=p'r'), após (l) cancelamentos na fronteira, e (k=|p'|), o comprimento do complemento depende de
[
m=\operatorname{LCP}(s,w).
]
Se (p') não é prefixo de (w), então (m=\operatorname{LCP}(p',w)). Se (p') é prefixo de (w), então
[
m=k+\operatorname{LCP}(r',w[k:]).
]
A condição (q\in D_2) exige (|q|=|s|+|w|-2m\le32).

## Índice

Para cada (r\in D_2), foram indexados todos os seus prefixos e o símbolo seguinte (ou sentinela de fim). A consulta usa:
- o prefixo exigido pelo cancelamento de fronteira, (\operatorname{inv}(p[|p|-l:]));
- quando (p') é prefixo do alvo, a continuação pelo prefixo correspondente de (w[k:]);
- rechecagem exata do cancelamento máximo e do comprimento do complemento.

Assim, o índice evita materializar uma chave para cada par de comprimentos de prefixo e sufixo. A lógica foi comparada com força bruta.

## Validação restrita

- (D_2) completo foi construído; índice de teste restrito às primeiras 2.500 palavras lexicográficas.
- 16 valores de (p) por alvo, 2.500 valores de (r) por (p): 40.000 pares por alvo.
- Os três alvos: 1 candidato de comprimento admissível por alvo, conjuntos do índice idênticos aos da força bruta.
- 27.347 chaves de prefixo e 73.322 postings.
- Tempo de consulta: 0,00531 s; 0,00477 s; 0,00484 s por alvo.
- Controle positivo sintético: alvo de comprimento 60; o índice recuperou o fator (r) conhecido e a redução literal recuperou (q), com igualdade exata dos conjuntos.

## Limites

A comparação é restrita a 2.500 palavras e 16 amostras de (p) por alvo. Ainda não há índice integral nem decisão de pertinência em (C^6). A estrutura anterior de 583-AJ indexava a orientação errada do cancelamento e está supersedida.
