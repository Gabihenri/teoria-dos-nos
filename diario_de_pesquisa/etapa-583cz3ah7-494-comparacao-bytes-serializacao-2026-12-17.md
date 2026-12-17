# Etapa 583-CZ.3-AH.7.494 — comparação de bytes de serialização

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** main

## Pergunta

A economia ideal de largura fixa observada em AH.493 se traduz em arquivos menores? Comparamos bivariada, Laurent e radix usando os mesmos dados de trocas válidas.

## Método

O verificador reconstrói os histogramas por classe e mede UTF-8 em JSON compacto, CSV com cabeçalho, gzip determinístico dos dois formatos. Multiplicidades e assinaturas de classe são incluídas. Cada representação é validada antes da contagem de bytes. A projeção Laurent é comparada como representação projetada, não como codificação sem perda do par original.

## Artefatos

- Protocolo: fundamentals/protocol-serialization-cost-three-representations.md
- Verificador: scripts/verify_stage583cz3ah7_494_serialization_cost.py
- Testes: scripts/tests/test_stage583cz3ah7_494_serialization_cost.py
- Workflow: .github/workflows/verify-stage583cz3ah7-494.yml

## Estado

Pendente de CI, inspeção do artefato e testes.
