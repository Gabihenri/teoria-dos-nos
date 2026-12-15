# Etapa 468 — perfil de crescimento Laurent por camada — 15/12/2026

## Objetivo

Separar três quantidades que não devem ser confundidas:
1. número de estados de conectividade ativos;
2. suporte Laurent de cada coeficiente e suporte total;
3. tamanho em bits dos coeficientes inteiros.

## Método

A instrumentação acompanha cada camada da DP esparsa e registra estados vivos, termos não nulos, maior suporte por estado, expoentes mínimo/máximo, maior coeficiente, fusões de transições e cancelamentos exatos de coeficientes no mesmo expoente.

Cinco famílias determinísticas cobrem larguras de 2 a 4 fios e comprimentos até 40 cruzamentos. Prefixos curtos são comparados exatamente com a DP SymPy.

## Cuidado interpretativo

Uma fusão de estados não implica cancelamento de polinômios; um cancelamento local de coeficientes não mede todas as simplificações algébricas globais. O experimento caracteriza famílias escolhidas e não fornece limite de pior caso.

## Próxima etapa — 469

Usar os perfis para identificar padrões de suporte estável, crescimento e cancelamento; formular conjecturas apenas para famílias explícitas e procurar contraexemplos em palavras aleatórias reproduzíveis.

**Status:** aguardando CI.


## Resultados preliminares homologados — CI 49543851542

Os cinco perfis e as cinco verificações independentes de prefixos passaram. O maior suporte por estado foi 40 para a palavra positiva de 2 fios; a palavra alternada correspondente manteve suporte máximo 1 e registrou 40 cancelamentos exatos. Para 3 fios, o padrão positivo alcançou suporte máximo 11 e 235 cancelamentos; o padrão em blocos de três teve suporte máximo 1. Para 4 fios, o padrão alternado alcançou 14 estados, suporte máximo 7 e 148 cancelamentos.

Os coeficientes máximos tiveram comprimento de 1 ou 2 bits nos exemplos testados. Isso não constitui limite geral: são apenas cinco famílias determinísticas. Uma execução adicional foi iniciada para exportar também os dados camada a camada ao certificado versionado.
