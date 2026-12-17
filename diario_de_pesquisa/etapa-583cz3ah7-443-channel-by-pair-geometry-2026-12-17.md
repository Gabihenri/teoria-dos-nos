# Etapa 583-CZ.3-AH.7.443 — canais de resíduos por classe geométrica

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Como os resíduos primário e secundário se distribuem conjuntamente entre as classes árvore–árvore, corda–árvore e corda–corda?

## Método

Cruzar o censo AH.7.429 com a classificação geométrica AH.7.434. Cada cenário recebe exatamente um estado mutuamente exclusivo: nenhum canal, somente primário, somente secundário ou ambos. Para cada classe, calcular marginais, união, taxas e número de pares.

## Invariantes

- Árvore–árvore: 21 pares, 72 cenários e 6 cenários residuais.
- Corda–árvore: 77 pares, 286 cenários e 9 cenários residuais.
- Corda–corda: 55 pares, 220 cenários e nenhum cenário residual.
- Total: 153 pares, 578 cenários e 15 cenários residuais.

Os canais marginais podem se sobrepor; a tabela de quatro estados evita somá-los como eventos mutuamente exclusivos.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_443_channel_by_pair_geometry.py`
- Testes: `scripts/tests/test_stage583cz3ah7_443_channel_by_pair_geometry.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-443.yml`

## Estado

Implementação publicada; aguardando CI. A tabela numérica completa será registrada após a execução integral.

## Escopo

Tabulação exata do censo finito, condicionada à árvore-base AH.421. Não estabelece causalidade, probabilidade, independência, universalidade ou invariância topológica.
