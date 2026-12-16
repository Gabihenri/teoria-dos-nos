# Etapa 583-CZ.3-AH.7.4 — decomposição aditiva da MI por classe D8

**Data:** 16/12/2026  
**Estado:** protocolo e implementação preparados; CI e resultados homologados pendentes.

## Pergunta

Quais classes D8 respondem pela informação mútua dentro de cada grupo da partição AH.7.3? Em particular, qual classe explica a MI elevada do pequeno complemento (componentes com MI local nula)?

## Método

Para cada matriz de grupo 30×2, usar a decomposição exata:
I(W;H) = soma_w P(W=w) D_KL(P(H|W=w) || P(H)).
O termo por linha é não negativo e os 30 termos somam a MI do grupo, salvo tolerância numérica de 10^-12 bits. Recalcular para grupo de MI local positiva, complemento e matriz global.

## Verificações

- Reutilizar o censo AH.7.1 fixado no run 49803451685/artifact 17008002286.
- Reconstruir a partição por MI local > 10^-15 bits e reconciliar todas as 60 células.
- Validar as 30 linhas D8 contra o histograma de proveniência.
- Exigir soma dos 30 termos de KL igual à MI recalculada de cada grupo.
- Não interpretar as MIs dos grupos como aditivas entre si; apenas a decomposição por linhas dentro de cada grupo é aditiva.

## Arquivos

- scripts/analyze_stage583cz3ah7_4_d8_mi_decomposition.py
- scripts/tests/test_stage583cz3ah7_4_d8_mi_decomposition.py
- .github/workflows/verify-stage583cz3ah7-4.yml

## Limites

Resultado descritivo da matriz rotulada finita. Sem IID, p-valores, causalidade ou reivindicação de invariância topológica.
