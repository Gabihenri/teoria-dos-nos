# Etapa 479 — comparação de grafias alternativas por elemento de trança — 15/12/2026

## Pergunta

A escolha de uma palavra shortlex por elemento de trança, usada na Etapa 478, preserva o melhor perfil DP que pode ser obtido por outras grafias do mesmo elemento dentro da bola de palavras de comprimento quatro?

## Método

Para cada largura:
1. enumerar todas as palavras conjugadoras até comprimento quatro;
2. agrupar por igualdade exata da ação fiel de Artin;
3. em cada classe finita de grafias, identificar a palavra shortlex;
4. formar os conjugados, verificar exatamente o colchete e avaliar todos os cortes cíclicos;
5. comparar, elemento a elemento, o melhor custo entre todas as grafias com o melhor custo da grafia shortlex;
6. comparar os ótimos globais com as Etapas 476 e 478.

Esta etapa testa explicitamente o limite conceitual da redução da Etapa 478: equivalência de elementos não implica igualdade de custo para grafias distintas.

## Resultados homologados

CI aprovada: [workflow 49548049206](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49548049206), job 152554489282.

| Fios | Palavras | Elementos distintos | Cortes avaliados | Elementos melhorados por grafia alternativa |
|---:|---:|---:|---:|---:|
| 2 | 31 | 9 | 1.188 | 0 |
| 3 | 341 | 115 | 10.688 | 0 |
| 4 | 1.555 | 469 | 36.700 | 0 |

Os ótimos globais por largura foram, respectivamente, [11,10,1,2], [59,17,9,5] e [66,7,5,14], idênticos aos das Etapas 476 e 478. Todos os colchetes foram preservados exatamente. O certificado reproduzível está em `certificados/borromean_stage479_alternate_spelling_comparison.json`.

**Conclusão delimitada:** dentro da bola finita de palavras de comprimento até quatro, nenhuma grafia alternativa melhorou o perfil DP de seu elemento em relação à grafia shortlex. Isso não prova otimalidade shortlex em todo o grupo de tranças.

## Limitações

A comparação é exaustiva apenas entre grafias no conjunto finito de palavras de comprimento até quatro. Não explora todas as palavras que representam cada elemento, não resolve conjugação e não inclui movimentos de Markov.

**Status:** concluída e homologada; CI aprovada.
