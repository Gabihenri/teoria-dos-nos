# Etapa 482 — fecho limitado da apresentação de Artin

Data: 2026-12-15

## Implementação

Foi criado `scripts/borromean_stage482_artin_presentation_closure.py` com busca em largura sobre movimentos da apresentação padrão de Artin:

- inserção e cancelamento livre de pares adjacentes inversos;
- comutação distante para sinais arbitrários;
- relação de trança positiva e sua inversa, em qualquer contexto da palavra.

Cada aresta gerada é filtrada por igualdade exata da ação fiel de Artin. Cada extremo retido é novamente comparado com a ação da raiz. Para cada candidato, o perfil Laurent é calculado por todos os cortes cíclicos e a igualdade exata do colchete do fecho é exigida pelo verificador de perfil.

## Limites fixados para a primeira execução

- Raízes: representantes shortlex de elementos de trança no conjunto de palavras de comprimento até quatro.
- Profundidade BFS: 2.
- Comprimento máximo intermediário: 6.
- Larguras: 2 e 3 fios.
- Partição: 4 shards para dois fios e 16 para três fios.
- Python 3.12; SymPy 1.14.0.

O limite de comprimento é parte do domínio matemático da experiência, não apenas um detalhe computacional. Portanto, qualquer conclusão se restringirá ao subgrafo explorado sob profundidade dois e comprimento máximo seis.

## Critérios de validação

1. Conferir hashes e cardinalidades dos shards contra enumeração independente dos representantes.
2. Confirmar que todos os certificados foram publicados.
3. Conferir igualdade exata de Artin em cada aresta e extremo.
4. Conferir preservação exata do colchete para todos os perfis.
5. Agregar contagens sem confundir somas por raiz com conjuntos globalmente deduplicados.

## Estado

Código e workflow publicados na branch experimental `stage482-bounded-artin-relator-closure`. A execução automática foi solicitada pelo push do workflow; ainda não há resultado matemático homologado. Nenhuma alteração foi feita em `main`.


## Ajuste de auditoria do limite de comprimento

Na revisão dos primeiros certificados, identifiquei que a busca respeitava o teto de comprimento, mas a métrica publicada não contava explicitamente as inserções livres que deixavam de ser geradas quando a palavra já estava no limite. A enumeração de candidatos não foi ampliada nem alterada; corrigi apenas a contabilidade para registrar cada operação de inserção podada pelo teto. A execução foi disparada novamente para que os certificados finais tragam essa métrica corretamente. Os resultados da execução anterior ficam como preliminares, não como certificados finais.


## Resultado final e auditoria independente

A execução corrigida `49568289404` concluiu com sucesso (20/20 jobs). Todos os 20 certificados foram examinados.

A enumeração independente recompôs 31 palavras brutas e 9 elementos para dois fios, e 341 palavras brutas e 115 elementos para três fios. As cardinalidades e os 20 hashes SHA-256 dos shards coincidiram integralmente.

| Fios | Raízes | Extremos não triviais somados por raiz | Transições dirigidas | Inserções livres podadas pelo teto | Cortes cíclicos perfilados | Avaliações DP exatas | Raízes melhoradas |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 9 | 94 | 162 | 288 | 3.968 | 4.296 | 0 |
| 3 | 115 | 3.270 | 5.866 | 39.824 | 115.500 | 119.040 | 0 |

As quantidades de extremos são somas por raiz, não uma união global deduplicada. As inserções podadas contam as operações elementares que ultrapassariam o teto de comprimento seis.

Em todos os certificados: as arestas foram verificadas pela ação fiel de Artin, os extremos foram confirmados iguais à raiz e os perfis preservaram exatamente o colchete do fecho.

## Conclusão delimitada

Neste domínio finito — raízes shortlex do conjunto de palavras de comprimento até quatro, dois fios e três fios, profundidade BFS dois e comprimento intermediário máximo seis — a ampliação para movimentos da apresentação padrão de Artin não produziu melhoria estrita no objetivo.

Isto não prova otimalidade global nem esgota as classes de palavras equivalentes. A conclusão não inclui busca de conjugação geral nem movimentos de Markov.

Certificado agregado e hashes: `certificados/borromean_stage482_artin_presentation_audit.json`.
Execução: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49568289404
