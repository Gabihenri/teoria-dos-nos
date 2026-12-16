# Etapa 583-CZ.3-B — enumerador por degenerescência para ciclos simples de comprimento oito

**Data:** 16/12/2026  
**Estado:** implementação publicada; CI 49730876233 em execução; não homologada.

## Motivação

A Etapa 583-CZ.3-A mostrou que materializar os 2.528.166.848 caminhos orientados simples de comprimento quatro no lado das equações e os 2.245.764.534 do lado das incógnitas é inadequado. O grafo tem 2.984.225 arestas, mas degenerescência local calculada de 12.

## Estratégia

1. Reconstruir o grafo bipartido sem rótulos de coeficientes a partir da fonte auditada 583-CC.
2. Calcular uma ordem de remoção por grau mínimo (peeling), obtendo uma ordem de degenerescência.
3. Para cada vértice raiz v, exigir que os outros sete vértices do ciclo tenham rank maior que rank(v), fazendo v ser o mínimo único do ciclo.
4. Escolher um vizinho inicial a de v e enumerar caminhos simples de seis arestas entre a e outro vizinho b de v, no subgrafo de vértices com rank maior que rank(v).
5. Exigir rank(a)<rank(b), eliminando a orientação reversa. Cada ciclo simples de comprimento oito é contado uma vez.

O contador usa acumulador inteiro de 128 bits. A CI recompila com `-Wall -Wextra -Werror`, verifica o hash da fonte e executa a enumeração completa.

## Resultado local estrutural

- Degenerescência: 12.
- Grau máximo: 56 no lado das equações e 40 no lado das incógnitas.
- Ainda não há total homologado de ciclos simples de comprimento oito nesta etapa.

## Arquivos

- `scripts/borromean_stage583cz3b_degeneracy_eight_cycle_census.cpp`
- `.github/workflows/verify-stage583cz3b.yml`

## Estado de validação

A CI 49730779027 falhou inicialmente por formatação literal de quebras de linha no código; essa tentativa não produziu contagem. O código foi corrigido e compilou com sucesso na CI 49730876233. A etapa atual está na enumeração completa. Não homologar nem divulgar total de ciclos até a execução terminar, o artefato ser auditado e uma segunda verificação independente confirmar o resultado.

## Limites de interpretação

O objeto é o grafo bipartido de incidência sem os rótulos dos coeficientes. O total de ciclos 8 não será nulidade da matriz sobre F5 nem invariante de nó ou enlace. A ordenação por degenerescência torna a enumeração canônica, mas a contagem precisa ser auditada quanto à unicidade e ausência de repetições.

## Auditoria de desempenho — revisão em 16/12/2026

A compilação foi aprovada na CI 49730876233, mas a etapa de enumeração permaneceu em execução por mais de dez minutos, sem artefato ou resultado. Uma execução local independente também excedeu o limite de dez minutos usado no ensaio. Portanto, a abordagem atual não é operacionalmente validada.

Há uma ressalva algorítmica importante: a condição `rank(y) > rank(v)` mantém os vértices do ciclo acima da raiz mínima, mas **não** limita a ramificação em cada vértice à degenerescência 12. O grau de um vértice dentro do subgrafo induzido pelos vértices posteriores à raiz pode ser muito maior que 12. Assim, não é correto atribuir complexidade de ramificação limitada por 12 a esta DFS. O valor de degenerescência 12 é válido para o peeling global, mas não fornece, por si só, o limite de ramificação usado pela implementação.

A contagem produzida por esta implementação não deve ser usada. O código permanece como protótipo experimental, não homologado. A próxima subetapa deve substituir a enumeração bruta por um método com limite de complexidade demonstrado e validar primeiro em subgrafos menores com contagens exaustivas independentes.

## Situação das execuções remotas — 16/12/2026, 06:17 UTC

As execuções `49730876233` e `49730884821` continuam reportadas pelo GitHub Actions como `in_progress`, ambas paradas na etapa de enumeração e sem artefato publicado. A compilação foi concluída, mas não há contagem nem conclusão terminal para auditar. A implementação permanece experimental e não homologada; os resultados homologados das etapas CZ.3-C e CZ.3-D não dependem dessas execuções.
