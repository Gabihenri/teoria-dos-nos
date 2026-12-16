# Diagnóstico de escalabilidade da etapa AH.6 — 16/12/2026

**Estado:** diagnóstico de desempenho; não altera os dados, a definição matemática nem a implementação homologada AG. A extensão por componente permanece experimental.

## Evidência de referência

A auditoria AH.5 sobre 1.000 joins reais registrou tempo de execução de 766.022 ms (766,022 s), com RSS máximo de 1.156.088 KiB. A implementação AH.6 invoca o censo conjunto de estados de pares em cada join real, dentro de uma enumeração com 747.421.394 joins esperados.

Como estimativa de ordem de grandeza, uma extrapolação linear simples desse benchmark resulta em aproximadamente 572.541.231 s, ou 18,14 anos. Essa projeção não é previsão de runtime: AH.5 e AH.6 não são necessariamente idênticos em custo, a amostra pode não ser representativa e há overheads não lineares. Ainda assim, ela demonstra que a execução integral atual não deve ser tratada como uma tarefa de seis horas sem uma medição de throughput específica do kernel AH.6.

## Inspeção do caminho crítico

- O laço principal visita cada join real.
- Para cada join, ah3::packed_pair_state_census_sorted(...) recalcula os estados conjuntos dos dois conjuntos de caminhos admissíveis, incluindo histograma total e interseções por linhas, colunas e coordenadas exatas.
- ah3::classify(...) converte a tabela 32×32 em 30 classes D8 × 2 classes de holonomia.
- A matriz resultante é acumulada globalmente e por componente.

A semântica está bem definida e os oráculos diretos pequenos protegem a correção, mas o cálculo repetido por join é o provável gargalo. Não há evidência suficiente para afirmar que o censo esteja matematicamente incorreto; o problema observado é de viabilidade computacional.

## Decisão

1. Não iniciar mais execuções integrais concorrentes.
2. Não promover a extensão para main.
3. Interromper manualmente na interface GitHub Actions as execuções antigas que continuam consumindo recursos, pois as ferramentas GitHub disponíveis nesta sessão não expõem uma ação de cancelamento.
4. Antes de qualquer novo censo completo, criar uma revisão de desempenho isolada que:
   - meça AH.6 em amostras estratificadas de joins reais (por tamanho dos conjuntos de caminhos, grau e componente);
   - reporte joins/s, decomposições/s, tempo por fase e pico de memória;
   - compare cada tabela 30×2 otimizada com o kernel atual e com o oráculo direto em amostras pequenas;
   - preserve exatamente as exclusões, a canonicalização D8, a holonomia e as reconciliações AG;
   - só autorize uma execução longa após estimativa empírica de tempo total e margem de memória.
5. Investigar reutilização de histogramas conjuntos (assinatura × padrão) e pré-computação das interseções por caminho/linha/coluna, evitando reconstruir a tabela 32×32 integralmente a cada join. Qualquer cache deve ser limitado e contabilizado; não presumir que o ganho seja válido sem equivalência exata com o kernel de referência.

## Limites de interpretação

A estimativa de 18,14 anos é uma extrapolação ilustrativa do benchmark AH.5, não um resultado empírico do AH.6. As execuções 49789936134, 49790097614 e 49790889684 continuavam na etapa de enumeração integral, sem artefatos observáveis; a execução agregada 49788331941 em main também não apresentava resultado. A CI de compilação 49790889677 foi concluída com sucesso, o que não valida o tempo de execução integral.

A hipótese de associação entre palavra D8 e holonomia permanece sem avaliação: não há matriz conjunta global nem matrizes por componente obtidas e reconciliadas.
