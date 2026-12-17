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

**Homologada computacionalmente** após conclusão da execução CI `50124330545`: job `serialization-cost` concluído com sucesso; etapa de medição, publicação do resumo, upload do artefato e testes unitários AH.494 concluídos com sucesso. O artefato `ah494-serialization-cost` está disponível (ID `17150205004`, SHA-256 `6d20714e6c7a62ffbdfc20dbcf8e30a4f206226050b8d81f8c50a59f6c8dea85`). A homologação é restrita ao verificador, aos testes e aos esquemas/dados definidos nesta etapa.

## Resultado preliminar do artefato

O artefato \`ah494-serialization-cost\` foi baixado e inspecionado. Para 828.696 trocas válidas, oito classes e 348 termos bivariados/radix (120 termos após projeção Laurent), os tamanhos medidos foram:

| Representação | JSON compacto | JSON gzip | CSV | CSV gzip |
|---|---:|---:|---:|---:|
| Bivariada | 3.781 B | 1.266 B | 5.699 B | 1.473 B |
| Laurent | 1.300 B | 457 B | 1.857 B | 518 B |
| Radix | 3.443 B | 1.248 B | 5.356 B | 1.444 B |

No esquema testado, radix economizou 338 B em JSON, 18 B em JSON gzip, 343 B em CSV e 29 B em CSV gzip frente à bivariada. Laurent é menor, mas perde a informação do par \((X,Y)\), conforme AH.490–AH.491. O artefato confirma reconstrução das três representações e decodificação radix exata.

**Estado de CI:** execução \`50124330545\`; cálculo e publicação do artefato concluídos com sucesso, mas os testes unitários ainda estavam em execução na última consulta. Portanto, estes números são preliminares e a etapa permanece pendente de homologação.