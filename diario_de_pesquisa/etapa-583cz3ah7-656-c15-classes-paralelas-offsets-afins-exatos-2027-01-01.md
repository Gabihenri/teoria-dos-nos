# AH.7.656-C15 — classes paralelas e offsets afins exatos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após correção de representação  
**CI principal:** [run 53083496713](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53083496713) — sucesso

## Objetivo

Examinar as equações afins e distinguir registros de equações de hiperplanos geométricos distintos. A auditoria identificou que múltiplos escalares de uma mesma equação normalizada podem representar o mesmo hiperplano, embora apareçam como tuplas diferentes.

## Resultados corrigidos por normalização exata

**Família transportada:** 64 registros de equações; 56 hiperplanos geométricos distintos; 8 registros redundantes. Multiplicidade: 48 hiperplanos aparecem uma vez e 8 aparecem duas vezes. Há 6 direções paralelas, com histograma de tamanhos geométricos {3:1, 5:1, 7:1, 11:1, 15:2}.

**Família padrão:** 38 registros; 36 hiperplanos geométricos distintos; 2 registros redundantes. Multiplicidade: 34 hiperplanos aparecem uma vez e 2 aparecem duas vezes. Há 9 direções paralelas, com histograma {2:3, 3:4, 7:1, 11:1}.

A normalização usa o primeiro coeficiente não nulo do vetor normal e ajusta o offset pela mesma escala. A CI 53083496713 terminou com sucesso após a correção e confirmou a partição por equações geométricas normalizadas.

## Correção metodológica

As contagens 64 e 38 usadas em etapas anteriores são contagens de registros de equações, não de hiperplanos geométricos distintos. Em análises de incidência e multiplicidade, registros proporcionais podem inflar contagens e precisam ser deduplicados antes de qualquer interpretação geométrica.

Assim, AH.653–AH.655 permanecem resultados certificados sobre os registros de equações processados, mas suas interpretações como incidência entre hiperplanos geométricos distintos ficam **sob auditoria**. AH.658 foi criada para deduplicar os hiperplanos e recomputar vértices e multiplicidades. Não usar os números anteriores como conclusão geométrica definitiva até essa auditoria terminar.

## Limites

A classificação de paralelismo e offsets é uma descrição afim exata nas coordenadas escolhidas. Não constitui classificação de automorfismos nem conclusão topológica global.

## Reprodutibilidade

A execução 53083496713 certificou a versão corrigida do verificador no commit 2482c474df4a7c0b1187de052da904e6756ae294. Os resultados foram extraídos do log oficial.
