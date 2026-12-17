# Etapa 583-CZ.3-AH.7.455 — comparação dos perfis isolados das arestas (0,1) e (2,3)

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.454 decompôs a única divergência da correspondência com aresta companheira (1,3). No cenário assinado (-1,+1), os valores conjuntos, o perfil isolado da companheira e o caso-base coincidem; a diferença entre os resíduos -6 e +2 está no perfil isolado da aresta perturbada: 127 para (0,1) e 119 para (2,3).

## Pergunta

Essa diferença isolada entre as arestas (0,1) e (2,3) aparece apenas no incremento -1 ou persiste em outros níveis de perturbação? Comparar os perfis completos para deltas -2, -1, +1 e +2.

## Método

- Reutilizar as enumerações homologadas de AH.425 (±1) e AH.426 (±2).
- Comparar as duas arestas nomeadas em cada delta comum admissível.
- Usar assinatura lexicográfica completa: custo MST, multiplicidade das MSTs, mínimo secundário, multiplicidade dos minimizadores secundários e árvores selecionadas.
- Não reduzir a comparação ao escalar secundário: diferenças de multiplicidade ou árvores também contam.
- Exigir exatamente um perfil isolado por aresta e delta, e concordância dos casos-base AH.425/AH.426.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_455_isolated_edge_response_asymmetry.py`
- Testes: `scripts/tests/test_stage583cz3ah7_455_isolated_edge_response_asymmetry.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-455.yml`

## Limites

A comparação é finita e restrita a duas arestas específicas do grafo ponderado. Uma diferença de perfil não prova causa, classe de equivalência, invariância topológica ou generalização para outras arestas/grafos. A interpretação dependerá da CI integral.

## Estado

Implementação publicada; CI pendente. Nenhum padrão será declarado antes da execução integral e dos testes.
