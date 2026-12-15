# Etapa 583-AM — correção do complemento e busca exata em cinco células

**Data:** 15/12/2026  
**CI:** [execução 49668677287](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49668677287), sucesso.  
**Artefato:** `borromean-stage583am-corrected-five-cell-search`, ID `16939633370`.

## Correção algébrica

Para palavras reduzidas (s,w), a redução de (s^{-1}w) cancela o sufixo de (s^{-1}) com o prefixo de (w). Esse cancelamento equivale ao maior prefixo comum entre (s) e (w), não entre (s^{-1}) e (w):
[
k=\operatorname{LCP}(s,w),\qquad
\operatorname{red}(s^{-1}w)=\operatorname{inv}(s[k:])\,w[k:].
]
Logo,
[
|\operatorname{red}(s^{-1}w)|=|s|+|w|-2k.
]
A rotina C++ foi corrigida para essa identidade e cruzada com o redutor literal em controles determinísticos.

## Busca corrigida

Para cada alvo distinto, foram examinados todos os (1.258.837\times1.123=1.413.673.951) pares ((p,c)\in D_2\times C). Total: 4.241.021.853 verificações; 112,7439 s agregados. Os três alvos tiveram resultado negativo em (C^5), com exaustão completa do domínio finito.

## Conclusão delimitada

A conclusão negativa anterior de 583-AF foi reproduzida com o complemento corrigido. Portanto, os três alvos não pertencem a (C^5) para (C) formado por conjugadores reduzidos de raio até 3. Isso não decide (C^6), células adicionais, conjugadores maiores ou o fecho normal completo.

A rotina anterior de 583-AF estava incorreta na orientação do cancelamento; esta etapa substitui a implementação anterior e confirma o resultado numérico, não a implementação antiga.
