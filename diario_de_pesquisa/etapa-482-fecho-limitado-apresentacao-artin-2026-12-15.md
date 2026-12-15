# Etapa 482 — fecho limitado da apresentação de Artin

Data de abertura: 2026-12-15  
Base: homologação da etapa 481, branch `stage481-independent-shard-audit`.

## Pergunta

A ausência de melhoria observada no fecho de profundidade dois persiste quando a busca usa uma apresentação de grupo completa em passos locais, incluindo cancelamento livre e suas consequências iteradas, em vez de somente inserções de pares inversos e as reescritas locais selecionadas na etapa 480?

## Sistema de movimentos

Para (B_n), com geradores (sigma_i):

1. Cancelamento e inserção livres: (sigma_i^epsilonsigma_i^{-epsilon}leftrightarrow 1).
2. Comutação distante: (sigma_i^epsilonsigma_j^deltaleftrightarrow sigma_j^deltasigma_i^epsilon), para (|i-j|>1) e sinais arbitrários.
3. Relação de trança positiva: (sigma_isigma_{i+1}sigma_ileftrightarrowsigma_{i+1}sigma_isigma_{i+1}).
4. Relação inversa: (sigma_i^{-1}sigma_{i+1}^{-1}sigma_i^{-1}leftrightarrowsigma_{i+1}^{-1}sigma_i^{-1}sigma_{i+1}^{-1}).

As regras serão aplicadas em qualquer contexto de palavra. Consequências com sinais mistos devem surgir apenas por sequências válidas dessas relações e cancelamentos; não se deve introduzir uma identidade mista sem demonstração.

## Protocolo proposto

- Manter as raízes shortlex já auditadas, sem ampliar silenciosamente o universo de raízes.
- Explorar por busca em largura, com limite explícito de comprimento e/ou profundidade.
- Deduplicar palavras e verificar cada aresta por igualdade exata da ação fiel de Artin.
- Para cada palavra admissível, verificar o polinômio de fecho exatamente e comparar todos os cortes cíclicos pelo perfil Laurent já definido.
- Particionar deterministicamente por raiz; publicar hashes e cardinalidades por shard.
- Fazer auditoria independente dos shards e registrar limites de recursos, truncamentos e fronteira efetivamente explorada.

## Critérios de aprovação

1. Cada movimento gerado preserva a ação de Artin; qualquer violação interrompe o job.
2. Cada perfil comparado preserva exatamente o colchete do fecho.
3. A cobertura de raízes e shards é verificada por hashes independentes.
4. Resultados de busca truncada são descritos como resultados limitados, nunca como fecho completo ou prova de ótimo global.

## Relação com a etapa 481

A etapa 481 está homologada para profundidade dois e famílias de reescrita herdadas da etapa 480. A etapa 482 amplia o sistema de movimentos incluindo cancelamento livre em ambas as direções e sequências mais longas. Ela não altera os certificados anteriores.

## Estado

Abertura metodológica. Nenhum resultado computacional da etapa 482 foi produzido ainda. Antes da execução, implementar e testar o gerador de vizinhança e escolher um limite que caiba em recursos reprodutíveis.
