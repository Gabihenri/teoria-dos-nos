# Etapa 583-CZ.3-AH.7.457 — extensão do domínio de perturbações unitárias de arestas

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

A classificação das respostas por aresta obtida na AH.456 permanece estável quando o domínio discreto de perturbações é ampliado de Δ em {-2,-1,+1,+2} para Δ em {-3,-2,-1,+1,+2,+3}?

## Método

- Reutilizar a reconstrução do grafo-base validada em AH.456.
- Conferir novamente os invariantes do caso-base: custo MST 15, duas MSTs, mínimo secundário 124 e multiplicidade secundária 1.
- Para cada uma das 18 arestas, enumerar exaustivamente as árvores geradoras em cada perturbação admissível de Δ em {-3,-2,-1,+1,+2,+3}.
- Excluir apenas cenários em que o peso perturbado seja não positivo.
- Classificar separadamente as assinaturas numéricas e completas; esta última inclui a identidade exata das árvores selecionadas.
- Incluir o domínio admissível de cada aresta na assinatura, evitando equiparar perfis com domínios distintos.
- Conservar a enumeração direta como referência independente; não inferir estabilidade contínua.

## Implementação publicada

- Verificador: `scripts/verify_stage583cz3ah7_457_extended_edge_perturbation_domain.py`
- Testes: `scripts/tests/test_stage583cz3ah7_457_extended_edge_perturbation_domain.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-457.yml`

## Estado de validação

**Homologada computacionalmente** na CI `50104705563` (cálculo integral, publicação do artefato JSON e testes unitários aprovados). Resultado exato: 108 cenários candidatos, 93 admissíveis e 15 excluídos por peso não positivo. Permanecem 15 classes numéricas e 15 completas, com distribuição 14 unitárias e uma de tamanho 4: {(1,5),(1,6),(4,6),(5,6)}. A árvore selecionada-base é vencedora única em 66 dos 93 cenários. A distribuição das classes coincide com AH.456 no domínio ampliado; trata-se de estabilidade apenas para este censo discreto.

## Limites

O estudo é um censo discreto exaustivo de perturbações isoladas em um único grafo ponderado finito. Não demonstra raio de robustez contínua, causalidade, automorfismo, equivalência topológica ou invariante topológico. A ampliação do intervalo de deltas não autoriza generalização para outros grafos.
