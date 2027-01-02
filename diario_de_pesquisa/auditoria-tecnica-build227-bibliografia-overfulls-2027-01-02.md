# Auditoria técnica do build 227 — bibliografia e overfulls (02/01/2027)

## Identificação

- Run: `53261659321`, build 227.
- Commit compilado: `274aa12619d89608f7659460624567bcd2043300`.
- Resultado CI: success em todas as etapas.
- Artefato: `18450987196`.
- PDF: 213 páginas, 468 × 684 pt, 647.618 bytes; `Tagged: no`.

## Bibliografia validada no .bbl

BibTeX leu `references.bib`, processou 19 entradas e reportou zero warnings. Não foram encontradas referências cruzadas ou citações indefinidas no `.log`.

O `.bbl` confirma as correções posteriores ao build 218:
- `Birman1975`, ano 1975, em lugar de `Birman1974`/1974;
- `Moser1971` com iniciais L. E. (Louise Elizabeth);
- Alexander, Fox e Milnor com número de fascículo e DOI JSTOR verificados;
- Washington com DOI Springer;
- Quillen com H. Bass como editor e coletânea `Higher K-Theories`;
- Queffelec como H. Queffelec.

As 19 entradas emitidas continuam sem `Rolfsen1976` e `Adams2004`. A decisão de citar ou remover essas duas entradas ainda deve ser tomada após revisão editorial do capítulo 1. O build processou corretamente os 19 itens efetivamente selecionados.

## Overfulls — resultado negativo da primeira correção com \path

O build 227 ainda apresenta os valores originais de overfulls severos nos caminhos de proveniência:

| Capítulo | Linhas | Overfull |
|---|---:|---:|
| 21 | 14 | 0,31857 pt |
| 30 | 179–182 | 298,28241 pt |
| 31 | 100–107 | 195,4948 pt |
| 32 | 109–116 | 111,42386 pt |
| 33 | 6–12 | 187,4894 pt |
| 33 | 154–159 | 172,70894 pt |
| 34 | 6–12 | 165,47453 pt |
| 41 | 48–59 | 1,30823 pt |

A substituição inicial por `\\path{...}` não resolveu as quebras: o log do build 227 mostra que os nomes continuam compondo linhas excessivamente largas. Não se deve declarar essa correção eficaz.

## Correção adicional já aplicada, aguardando build 232

Os cinco arquivos de capítulo 30–34 foram atualizados novamente, agora com fragmentação explícita dos caminhos em blocos curtos `\\texttt{...}\\allowbreak`, preservando integralmente cada nome de arquivo:

- cap. 30: commit `d50f9e3e`;
- cap. 31: commit `ba49d8b5`;
- cap. 32: commit `c1ade357`;
- cap. 33: commit `ef96bed4` (duas ocorrências);
- cap. 34: commit `e60a86ca`.

O workflow LaTeX build 232 (run `53261870248`) foi acionado para o HEAD que contém essas quebras explícitas. A redução só será aceita após leitura do novo `.log`; não se presume que `\\allowbreak` tenha resolvido o problema.

## Índice e inspeção visual

O PDF mantém 213 páginas e o índice remissivo é gerado na página física 213, com 12 entradas. A curadoria editorial continua incompleta: as entradas atuais vêm somente dos capítulos 1–4. A tabela do capítulo 40 foi inspecionada em ampliação no build 218 e permaneceu legível, sem ultrapassar a largura da página; sua fonte não mudou entre os builds 218 e 227.

## Conclusão

Build 227 valida a correção bibliográfica e confirma zero warnings BibTeX e ausência de referências/citações indefinidas. **Não valida a correção tipográfica dos caminhos**, pois os overfulls continuam nos valores de base. O build 232 é a prova necessária para avaliar a segunda correção. A torção da colagem geométrica original C15 permanece em aberto.
