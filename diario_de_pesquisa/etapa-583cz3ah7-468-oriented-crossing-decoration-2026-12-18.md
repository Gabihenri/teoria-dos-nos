# Etapa 583-CZ.3-AH.7.468 — decoração orientada dos cruzamentos — 18/12/2026

**Branch:** `research/ah7-468-oriented-crossing-decoration`  
**Base:** AH.7.467, branch `research/ah7-467-relative-boundary-extension`.

## Fundamentação
A projeção planar com dados over/under define o diagrama de nó/elo. Cada cruzamento orientado recebe sinal, conforme convenção de orientação do plano e das componentes. KnotInfo documenta Gauss, extended Gauss, DT e PD codes e observa que códigos distintos armazenam dados diferentes; a convenção de sinal deve ser explícita. Bar-Natan & van der Veen apresentam sinais de cruzamento associados à orientação e ao over/under.

## Convenção AH.7.468
Em cada cruzamento, quatro darts cíclicos d0,d1,d2,d3 formam dois pares opostos. Um par é over, o outro under. Um dart de saída em cada par fixa a orientação tangente local. Definimos sinal + quando a direção under está um quarto de volta anti-horário da direção over; sinal - no caso horário. A convenção é explícita e deve ser convertida antes de comparar com bibliotecas que adotem outra convenção.

## Verificador
Verifica quatro darts distintos, partição over/under, oposição dos pares, dart de saída em cada fio e consistência do sinal declarado. Fixtures sintéticas cobrem sinais + e -, sinal errado, pares não opostos, partição inválida, identificadores duplicados e dart de saída inválido.

## Limites
O certificado valida somente a coerência dos dados locais fornecidos. Não extrai a decoração de uma imagem, não verifica que os pares de darts representam os fios geométricos reais de G2, não reconstrói arcos globais, nem certifica movimentos Reidemeister. Nenhuma fixture é derivada da figura G2.
