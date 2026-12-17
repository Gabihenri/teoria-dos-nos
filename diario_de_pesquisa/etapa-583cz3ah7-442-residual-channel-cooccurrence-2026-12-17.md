# Etapa 583-CZ.3-AH.7.442 — coocorrência dos canais de resíduos

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Os resíduos do custo primário (MST) e do critério secundário ocorrem nos mesmos cenários ou em cenários distintos? Qual é a interseção entre os canais?

## Método

Particionar cada cenário válido de AH.7.429 em quatro estados mutuamente exclusivos:
- nenhum canal não nulo;
- somente canal primário;
- somente canal secundário;
- ambos os canais não nulos.

Calcular as marginais e a união pela identidade de inclusão-exclusão. Registrar perfis por par de arestas e direção. A classificação não soma magnitudes de resíduos; apenas identifica não nulidade em cada canal.

## Verificações

O resultado deve recuperar 578 cenários válidos, 15 cenários na união, 3 cenários com canal primário e 14 com canal secundário. A interseção deve satisfazer:
`|P ∩ S| = |P| + |S| - |P ∪ S|`.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_442_residual_channel_cooccurrence.py`
- Testes: `scripts/tests/test_stage583cz3ah7_442_residual_channel_cooccurrence.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-442.yml`

## Estado

Implementação publicada; aguardando CI. A interseção e os perfis detalhados serão registrados após a execução integral.

## Escopo

Diagnóstico exato do censo finito AH.7.429. Canais são indicadores sobrepostos; o resultado não é causal, probabilístico nem universal.
