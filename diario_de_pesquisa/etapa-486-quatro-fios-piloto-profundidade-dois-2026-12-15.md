# Etapa 486 — piloto de profundidade dois para quatro fios

Data: 2026-12-15

## Motivação

A Etapa 485 foi concluída para os 469 representantes de B_4 na bola de palavras de comprimento quatro. A vizinhança de um passo não produziu melhoria estrita do perfil (66, 7, 5, 14). A etapa seguinte investiga se sequências de dois movimentos locais podem produzir melhoria, sem ampliar prematuramente a execução para todos os representantes.

## Protocolo do piloto

- Quatro fios; mesmos 469 representantes shortlex deduplicados pela ação fiel de Artin.
- Executar profundidade BFS 2 para o shard 0 de 64 (aproximadamente 7–8 raízes).
- Teto de comprimento intermediário 8.
- Mesmos movimentos locais da apresentação de Artin, em contextos arbitrários: cancelamento/inserção de pares inversos, comutação distante e Yang–Baxter positiva/inversa.
- Cada aresta é verificada pela ação fiel de Artin.
- Cada corte cíclico deve preservar exatamente o polinômio do bracket do fecho.
- Medir expansão de estados, transições, podas, cortes, avaliações DP, memória operacional indireta e tempo de execução reportado pelo CI.

## Critério para escalar

Não disparar automaticamente 64 shards de profundidade dois. Primeiro inspecionar o certificado e os tempos do piloto. Escalar somente se a expansão e o custo por raiz permitirem estimativa razoável dentro do timeout de 120 minutos por job. O piloto também deve confirmar se há alguma melhoria estrita; ausência de melhoria em um shard não permite conclusão sobre os demais.

## Estado

- Branch: stage486-four-strand-depth-two-pilot
- Script: scripts/borromean_stage486_artin_presentation_four_strands_depth_two.py
- Workflow: .github/workflows/borromean-stage486-depth-two-pilot.yml
- Escopo inicial: shard 0/64, profundidade 2, teto 8.
- A branch main permanece inalterada.


## Auditoria independente preliminar da expansão BFS

Antes da disponibilização do artefato do GitHub Actions, foi reproduzida localmente a vizinhança combinatória do shard 0 usando a função de movimentos já auditada na Etapa 485 e a mesma partição round-robin dos 469 representantes. Em seguida, a implementação foi alinhada linha a linha com `presentation_neighbors` e `bounded_neighborhood` da Etapa 486, incluindo o filtro de igualdade pela ação fiel de Artin.

Resultados reproduzidos para as oito raízes do shard 0:

| Métrica | Profundidade 1 | Profundidade 2 |
|---|---:|---:|
| Estados novos na camada 1 | 179 | 179 |
| Estados novos na camada 2 | — | 3.566 |
| Estados não triviais distintos somados por raiz | 179 | 3.745 |
| Transições dirigidas geradas | 179 | 6.540 |
| Inserções podadas pelo teto | 0 | 0 |

A geração/deduplicação das duas camadas levou aproximadamente 0,17 s na reprodução local. Esse tempo não inclui os cálculos dos perfis cíclicos nem a programação dinâmica exata, portanto não estima a duração integral do job.

A expansão da segunda camada é cerca de 19,9 vezes o total de estados da primeira camada, no shard analisado. Isso justifica manter a execução restrita ao piloto até obter as métricas algébricas e o certificado do CI.

**Status epistemológico:** reprodução independente preliminar da expansão combinatória; ainda não é validação do certificado Stage 486, nem auditoria das avaliações DP, da preservação dos brackets em todos os cortes ou do resultado de melhoria do objetivo. Não extrapolar para os outros 63 shards.

