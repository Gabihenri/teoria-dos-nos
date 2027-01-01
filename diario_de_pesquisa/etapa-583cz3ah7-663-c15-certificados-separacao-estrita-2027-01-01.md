# Etapa AH.7.663-C15 — certificados racionais de separação estrita do domínio

**Data:** 01/01/2027  
**Estado:** Verificado computacionalmente; homologado por CI.  
**Verificador:** `verificadores/ah7663_c15_strict_domain_separation.py`  
**Workflow:** `53085175476` — sucesso.

## Objetivo

Produzir certificados exatos de que os hiperplanos sem incidência com vértices de posto quatro não interceptam o cubo adaptado fechado. Para cada hiperplano, avaliou-se a forma afim nos 16 vértices do domínio; como uma função afim atinge seus extremos em vértices de um politopo, sinais estritos iguais em todos os cantos certificam separação estrita do cubo.

## Resultados

- Transportado: 38 hiperplanos sem incidência de posto quatro; 36 ficam estritamente acima e 2 abaixo do domínio.
- Padrão: 8 hiperplanos sem incidência; todos ficam estritamente acima.
- A menor margem assinada absoluta reportada em cada orientação é (1/2).
- A CI confirmou que todos os 46 hiperplanos estão estritamente separados dos 16 cantos do domínio.

## Interpretação e ressalvas

A separação estrita é uma afirmação exata para o cubo adaptado fechado e para as equações racionais deduplicadas do modelo. Assim, os hiperplanos das classes de vizinhança vazia de AH.661 não interceptam esse domínio. A certificação por cantos é suficiente porque cada forma afim é linear e o domínio é o invólucro convexo desses 16 vértices.

O resultado não se estende automaticamente a outros domínios, ao prolongamento fora do cubo, ou a uma classificação topológica global dos arranjos.

## Verificação

A CI `53085175476` terminou com sucesso. O log registra os histogramas direcionais, a margem mínima (1/2) e a mensagem `PASS`.
