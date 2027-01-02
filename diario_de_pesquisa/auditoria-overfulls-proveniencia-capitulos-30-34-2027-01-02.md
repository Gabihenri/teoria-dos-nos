# Auditoria de overfulls severos e correções em lote — 02/01/2027

## Build-base
O build `53259874113` concluiu com sucesso no commit `c102379d76385abe0fed4018113a21e3feb1d9dc`, gerando PDF de 213 páginas. O log repetiu os avisos de citações indefinidas; as cinco chaves investigadas existem em `references.bib`. A sequência explícita BibTeX foi acrescentada ao workflow depois desse commit, portanto esse build não valida a mudança do workflow. A inspeção do log indica que os overfulls grandes são linhas de proveniência técnica em `\url`/monoespaçado, não equações nem tabelas.

## Mapa antes → depois

| Antes (log) | Arquivo e linhas da fonte | Causa | Correção aplicada |
|---:|---|---|---|
| 298.28241 pt | `ch30-integral-c15-gluing-synthesis.tex`, 179–181 | URL longa do registro AH.886 e referência ao índice | Dividida em segmentos `\texttt` com `\allowbreak`; conteúdo e destino preservados |
| 195.4948 pt | `ch31-arithmetic-multiplier-orbits-odd-orders.tex`, 100–107 | URL longa do documento técnico | Dividida em segmentos quebráveis `\texttt` |
| 111.42386 pt | `ch32-whitehead-torsion-lens-21.tex`, 109–115 | URL longa do documento técnico | Dividida em segmentos quebráveis `\texttt` |
| 201.2939 pt | `ch33-explicit-spatial-reidemeister-iii.tex`, 6–12 | Caminho longo do dossiê técnico em monoespaçado | Segmentado com `\allowbreak` |
| 186.49155 pt | `ch33-explicit-spatial-reidemeister-iii.tex`, 154–159 | Repetição do caminho longo na proveniência | Segmentado com `\allowbreak` |
| 179.80464 pt | `ch34-svg-geometric-correspondence-reidemeister-iii.tex`, 6–12 | Caminho longo do dossiê técnico em monoespaçado | Segmentado com `\allowbreak` |

Os valores “depois” ainda não estão medidos: dependem de nova compilação. Não foi removido conteúdo nem alterado qualquer resultado matemático. Nenhum dos seis overfulls era causado por equação longa ou tabela. A tabela do Capítulo 40 já havia sido convertida para `tabularx` no commit `c102379d`; esse ajuste será avaliado no próximo log.

## Referências e bibliografia no build-base
O build-base ainda reportou citações indefinidas, incluindo `Milnor1971`, `Quillen1973`, `Neukirch1999`, `Cohen1993` e `DavisKirk2001`, apesar das entradas existirem no arquivo BibTeX. Esse run não contém a alteração posterior do workflow que solicita `latexmk -bibtex` e inclui `.aux/.bbl/.blg` no artefato de diagnóstico. A causa de processamento ainda precisa ser confirmada no build subsequente e no conteúdo real de `.blg` e `.bbl`.

## Commits
- Cap.30: `ca787262222b4ffa1c3c36581075a320cf7e226c`
- Cap.33: `75937c2102d25e097f0da46d42827bb1ba04a693`
- Cap.34: `1f84af06de37ed779bc3fb94d34a57bf22eb10a2`
- Cap.31: `837a85a2bebfefe8c1e9faea26a01639f629facc`
- Cap.32: `aa2a2f42f1f225b92fdf0dd2e19daaff28003640`

## Próxima auditoria
O novo PDF deve confirmar a redução dos seis overfulls, avaliar a tabela do Capítulo 40 e reinspecionar visualmente os capítulos 38–43. O build-base não fornece essa confirmação. A publicação Pages deve ser aberta diretamente após a execução; Pages success isolado não substitui a inspeção do conteúdo servido.

## Ressalvas
A torção da colagem geométrica original C15 permanece em aberto. AH.854 não está homologada como auditoria completa; AH.886 permanece homologada apenas no escopo restrito. PDF/UA não certificado.
