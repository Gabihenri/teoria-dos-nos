# Auditoria do índice remissivo — build 242 (02/01/2027)

## Identificação

- Workflow LaTeX: run `53262448126`, build 242.
- Commit: `715147bdcebbde2ec24d45a4171ce003d98f5d3c`.
- Resultado: success.
- Artefato: `18451795337`.
- PDF: 214 páginas, 468 × 684 pt.
- BibTeX: 19 entradas processadas, zero warnings.
- Log: nenhuma referência/citação indefinida.
- MakeIndex: `main.idx` criado e `main.ind` lido pelo mestre.

## Entradas dos capítulos 5–10

O índice PDF inclui as entradas inseridas nos capítulos 5–10: Alexander invariant/Fox calculus; Alexander e Jones polynomials; Borromean rings; Milnor triple linking number; pretzel e torus knots; Dehn filling/surgery; Euler characteristic; genus e Seifert surface; ribbon graph, darts e permutation model; punctured torus e triangulation.

As páginas físicas 213–214 (páginas impressas 195–196) foram renderizadas e inspecionadas. A ordem alfabética, as subentradas, os números de página e a remissiva “Seifert genus, see genus” estão legíveis. Não há corte, sobreposição ou extrapolação da mancha. A página 214 contém apenas duas entradas, resultado da cobertura ainda parcial do índice; será reavaliada após a curadoria dos capítulos 11–43.

## Remissiva trefoil — ajuste posterior

O PDF do build 242 mostra `knot / trefoil` como subentrada, mas não mostra a remissiva autônoma `trefoil, see knot`. A fonte ainda apontava a remissiva para a subentrada aninhada `knot!trefoil`, que não foi renderizada como remissiva independente pelo MakeIndex. Em seguida, a fonte foi corrigida para apontar a remissiva ao termo-pai visível `knot` (`trefoil|see{knot}`). Essa correção é posterior ao build 242 e requer revalidação em novo build.

## Overfulls e referências

O `.log` do build 242 mantém os quatro overfulls residuais já medidos:
- 0,31857 pt — cap. 21, linha 14;
- 0,10214 pt — cap. 30, linhas 179–182;
- 3,70724 pt — cap. 33, linhas 6–12;
- 1,30823 pt — cap. 41, linhas 48–59.

Não há citações ou referências indefinidas. BibTeX processou 19 itens com `warning$ -- 0`. As chaves `Rolfsen1976` e `Adams2004` continuam ausentes do .bbl e exigem decisão editorial (citar ou retirar).

## Limites

Esta é uma auditoria do índice e do build, não uma auditoria visual de apelo gráfico dos capítulos. O PDF continua `Tagged: no`; PDF/UA permanece pendente. A curadoria dos capítulos 11–43 não foi realizada nesta etapa. A torção da colagem geométrica original C15 permanece em aberto.
