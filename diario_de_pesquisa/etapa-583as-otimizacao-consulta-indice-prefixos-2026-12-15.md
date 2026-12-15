# Etapa 583-AS — otimização das consultas no índice integral

**Data:** 15/12/2026  
**CI:** [execução 49671082921](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49671082921), sucesso.  
**Artefato:** `borromean-stage583as-optimized-full-index-query`, ID `16942145502`.

A consulta foi otimizada para realizar uma única busca hash por prefixo e percorrer apenas os buckets de símbolo seguinte permitidos.

Foram processados 256 valores de (p) por alvo. Os primeiros oito foram comparados com força bruta em (D_2), totalizando 10.070.696 pares por alvo; os conjuntos coincidiram exatamente. Os 256 valores produziram 1.500, 881 e 1.500 candidatos indexados agregados, respectivamente. O controle positivo sintético passou.

Tempos por alvo: 1,073 s; 1,009 s; 0,993 s, incluindo as oito verificações de força bruta.

**Limite:** a comparação força bruta cobre oito valores de (p) por alvo; não há ainda busca integral em (D_2^2).
