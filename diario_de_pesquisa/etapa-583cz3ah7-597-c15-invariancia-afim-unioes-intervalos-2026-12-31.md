# AH.7.597-C15 — invariância afim das classes de intervalos

**Data:** 31/12/2026

## Construção

Reconstrói-se a partição dos segmentos enumerados em classes de suportes transladados e as uniões racionais de intervalos de cada classe. Para cada segmento, aplica-se a transformação afim aos dois extremos e a parte linear \(H\) à direção primitiva. Procura-se então o segmento correspondente na enumeração original, permitindo translação inteira dos extremos e reversão da orientação.

A etapa verifica que cada classe é enviada integralmente a uma única classe-alvo e que a aplicação induz uma permutação bijetiva das classes finitas.

## Interpretação

A invariância das classes de suportes decorre aqui de correspondências exatas entre segmentos enumerados, com extremos comparados módulo \(\mathbb Z^4\). Isso dá uma auditoria combinatória da ação afim sobre a partição finita.

## Limites

O verificador não compara independentemente os intervalos normalizados das uniões em coordenadas de parâmetro, nem demonstra que a enumeração finita coincide com todas as arestas do arranjo toroidal. A conclusão é restrita à permutação das classes obtidas a partir dos segmentos enumerados.

## Próximo passo

AH.598: comparar explicitamente as uniões de intervalos sob a transformação afim, incluindo o fator de reparametrização ao transportar a direção primitiva.
