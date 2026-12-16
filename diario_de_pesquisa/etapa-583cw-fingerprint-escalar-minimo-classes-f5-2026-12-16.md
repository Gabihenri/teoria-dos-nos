# Etapa 583-CW — fingerprint escalar mínimo das 26 classes

**Data:** 16/12/2026  
**Estado:** verificador e CI publicados; homologação depende da execução e auditoria do artefato.

## Pergunta

O histograma completo de graus do lado-coluna, que separou as 26 classes na Etapa 583-CV, pode ser reduzido a estatísticas escalares ainda mais simples?

## Hipótese testável

Para cada classe exata, comparar:
- número de vértices-coluna (m_0);
- soma dos graus dos vértices-coluna (m_1), que é exatamente o número de arestas.

Esses são os dois primeiros momentos não normalizados do histograma de graus de coluna. A etapa testa também cada coordenada isoladamente, além de pares alternativos envolvendo número de linhas e número total de vértices.

## Procedimento

O verificador consome exclusivamente o artefato auditado da Etapa 583-CV, preservando os 26 representantes, suas multiplicidades e hashes de proveniência. Revalida as somas dos histogramas de coluna, dos rótulos de arestas e dos perfis conjuntos antes de comparar assinaturas. A etapa não reconstrói nem altera o sistema original.

## Critérios de homologação

1. Os 26 representantes devem ser preservados e suas multiplicidades somar 40.709.
2. Cada coordenada isolada (m_0) e (m_1) deve ser contabilizada sem presumir unicidade.
3. O par ((m_0,m_1)) deve distinguir as 26 classes.
4. O par alternativo (número de linhas, número de arestas) e o par (número total de vértices, número de arestas) serão comparados.
5. Os hashes do artefato CV e dos dados de origem devem permanecer no certificado.

## Limites

Mesmo que o par escalar separe estas 26 classes, isso não constitui critério universal de isomorfismo. A conclusão é específica à decomposição certificada do grafo bipartido de incidência rotulado sobre F5.
