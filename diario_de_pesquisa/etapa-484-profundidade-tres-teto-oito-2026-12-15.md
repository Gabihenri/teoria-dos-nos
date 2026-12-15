# Etapa 484 — profundidade três com teto de comprimento oito

Data: 2026-12-15  
Base: etapa 483 homologada, com 20/20 shards e auditoria independente dos hashes.

## Pergunta

A ausência de melhoria estrita observada na etapa 483 persiste ao aumentar a profundidade da busca em largura de dois para três, mantendo constante o teto intermediário de comprimento oito e o mesmo conjunto de raízes shortlex de comprimento até quatro?

## Protocolo

- Mesmas raízes shortlex e mesma deduplicação pela ação fiel de Artin da etapa 483.
- Mesmas relações da apresentação padrão de Artin e inserções/cancelamentos livres.
- Profundidade BFS aumentada para três.
- Teto de comprimento intermediário mantido em oito.
- Dois fios: quatro shards; três fios: dezesseis shards.
- Cada aresta será verificada pela ação fiel de Artin; os extremos serão comparados à raiz.
- Preservação exata do bracket de fecho e avaliação de todos os cortes cíclicos.

## Risco computacional

A etapa 483 acumulou 19.720 extremos de segunda camada somados por raiz no caso de três fios. A terceira camada pode crescer rapidamente. O workflow usa shards independentes, timeout de 120 minutos por job e não cancela execuções em andamento. Os resultados serão agregados apenas após a inspeção de todos os certificados.

## Limites

Mesmo que todos os shards passem, o resultado será limitado à profundidade três, teto oito, raízes de comprimento até quatro e dois/três fios. Não será uma prova de otimalidade global, nem incluirá solução geral do problema de conjugação ou movimentos de Markov.

## Estado inicial

Branch experimental: stage484-artin-depth-three-length-eight. A branch main não será modificada.
