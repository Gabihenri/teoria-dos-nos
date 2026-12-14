# Desenvolvimento — teorema de Reidemeister, categoria PL (14/12/2026)

## Objetivo

Construir uma prova do teorema de Reidemeister no quadro PL, independente em método da prova suave via singularidades de Whitney.

## Fontes efetivamente consultadas

1. A. Cattabriga e S. Francaviglia, *Knot Theory and Applications: Lecture Notes* (versão datada de 21 jun. 2022), §2.2, Teorema 2.2.9, e §2.4, Teorema 2.4.1. A fonte define subdivisões e movimentos triangulares; enuncia que ambient-isotopia PL equivale a equivalência por esses movimentos; e reduz a projeção de um movimento triangular a seis configurações locais.
2. T. Ciurca, K. Lau, A. Cahill e D. Leung, *Knot for Knovices* (Imperial College London, 2019), §§1.3 e 2.1. A fonte define isotopia elementar poligonal e apresenta uma redução diagramática por subdivisão, mas deixa os casos locais como exercício.
3. P. S. Ozsváth, A. I. Stipsicz e Z. Szabó, *Grid Homology for Knots and Links*, Appendix B, §B.1, como referência de comparação para a prova suave.

## Resultado registrado

Foi criado o capítulo fundamentos/03-teorema-reidemeister-prova-PL.md. A demonstração segue o esquema:
- ambient-isotopia PL → sequência finita de subdivisões e movimentos triangulares;
- subdivisão do triângulo de cada movimento em peças pequenas;
- classificação em seis configurações locais;
- tradução de cada configuração em isotopia planar e/ou movimentos I, II e III;
- concatenação finita das sequências diagramáticas.

## Ressalva matemática central

A fonte de Cattabriga–Francaviglia não demonstra no próprio texto o Teorema 2.2.9: remete sua prova a uma referência externa, [10, Appendix A]. Assim, o capítulo não apresenta essa redução como demonstrada de forma independente. O lema auxiliar está enunciado e sua dependência externa é explícita.

Além disso, a fonte classifica os seis casos, mas a exposição escrita depende de figuras para conferir todas as variantes de sobre/baixo. O capítulo registra a classificação e deixa claro que uma exposição autônoma ainda precisa desenhar e verificar os subcasos. Não se declara a prova PL completamente fechada.

## Correção editorial

A leitura do arquivo suave revelou perda de barras invertidas em comandos LaTeX na versão anterior. O capítulo fundamentos/02-teorema-reidemeister-prova-suave.md foi corrigido e relido; a notação matemática voltou a estar íntegra.

## Comparação de métodos

- Suave: família de projeções, transversalidade e singularidades genéricas.
- PL: movimentos triangulares, subdivisão e análise combinatória local.

Os dois métodos chegam ao mesmo teorema sob hipóteses tame, mas têm dependências distintas. A equivalência entre as categorias suave e PL em dimensão 3 não elimina a necessidade de justificar as etapas específicas de cada prova.

## Próximas tarefas

1. Localizar e conferir a referência [10, Appendix A] usada para a equivalência PL por movimentos triangulares.
2. Desenhar e verificar as seis configurações locais, incluindo todas as variantes de sobre/baixo.
3. Só após essa auditoria, considerar o teorema de Reidemeister fechado no quadro PL.
4. Então avançar ao número mínimo de cruzamentos, começando por definições e exemplos demonstrados.
