# Etapa 441 — auditoria de pequena-cancelatividade da apresentação de Wirtinger — 15/12/2026

## Objetivo
Determinar se a apresentação de Wirtinger usada na Etapa 440 satisfaz uma hipótese de pequena-cancelatividade que justificaria tratar as substituições por arcos maiores como algoritmo completo de Dehn.

## Método
A partir dos três relatores de comprimento 10 do certificado da Etapa 329, o verificador constrói o conjunto simetrizado de todos os conjugados cíclicos dos relatores e de seus inversos. Remove duplicatas e compara todos os pares distintos para encontrar o maior prefixo comum, isto é, o maior piece.

## Resultado calculado
A auditoria produz 60 palavras cíclicas simetrizadas distintas. O maior piece tem comprimento 5, em relatores de comprimento 10. Há exemplos de sobreposição de comprimento 5 entre conjugados cíclicos de relatores distintos.

Assim, a condição estrita (C'(1/6)) falha; também falha (C'(1/2)) na forma estrita. Portanto, não podemos invocar o teorema clássico de pequena-cancelatividade para declarar que o redutor da Etapa 440 é completo.

## Consequência
Cada substituição da Etapa 440 continua sendo uma identidade válida no grupo apresentado. O que não é válido é interpretar a ausência de redução como prova de não trivialidade ou de não conjugação. A busca limitada continua apenas uma busca parcial.

## Próximo método
Construir diagramas de van Kampen explícitos para as palavras de diferença, ou obter um sistema de reescrita completo demonstrado para esta apresentação. Não usar a falha do redutor como evidência negativa.

**Status:** verificado — GitHub Actions run [49532693462](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49532693462), job `verify-stage441`, success.

A execução confirmou 60 palavras cíclicas simetrizadas distintas e maior piece de comprimento 5. Logo C'(1/6) falha. O certificado registra exemplos explícitos e a conclusão metodológica.
