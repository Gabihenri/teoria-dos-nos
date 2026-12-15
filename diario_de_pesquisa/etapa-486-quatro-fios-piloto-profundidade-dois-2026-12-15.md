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
