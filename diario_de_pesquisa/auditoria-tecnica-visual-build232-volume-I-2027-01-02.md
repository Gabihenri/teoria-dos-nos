# Auditoria técnica e visual do build 232 — Volume I (02/01/2027)

## Identificação

- Workflow: Build Volume I LaTeX proof, run `53261870248`, build 232.
- Commit compilado: `e60a86ca608c66f13c9917200d77a466f20c3c31`.
- Resultado CI: success em todas as etapas.
- Artefato: `18450453606`.
- PDF: 213 páginas, 468 × 684 pt, PDF 1.7, 647.581 bytes.
- Fontes: incorporadas; validação CI aprovada.
- Acessibilidade: `Tagged: no`; PDF/UA permanece pendente.

## Bibliografia, .bbl, .blg e .log

- BibTeX leu `references.bib`, processou 19 entradas e registrou `warning$ -- 0`.
- O `.bbl` contém 19 itens.
- As entradas emitidas incluem `Birman1975` (1975), `Moser1971` com iniciais L. E., `Queffelec2025` como H. Queffelec, `Quillen1973` com a coletânea corrigida `Higher K-Theories` e os campos de editor atualizados.
- O `.log` não contém citações ou referências cruzadas indefinidas.
- `Rolfsen1976` e `Adams2004` não aparecem no `.bbl`; a decisão editorial de citá-las no texto ou removê-las continua pendente.
- A execução processou as 19 entradas efetivamente selecionadas, sem warnings BibTeX.

## Overfulls — resultado da segunda correção dos caminhos

O `.log` contém somente três overfulls:

| Arquivo/capítulo | Linhas | Excesso |
|---|---:|---:|
| Cap. 30 | 179–182 | 0,10214 pt |
| Cap. 33 | 6–12 | 3,70724 pt |
| Cap. 41 | 48–59 | 1,30823 pt |

Os overfulls severos dos capítulos 30–34 desapareceram. Em comparação com o build 227, a maior redução foi de 298,28241 pt para 0,10214 pt no capítulo 30; no capítulo 33, de 187,4894 pt para 3,70724 pt. O capítulo 32 e a segunda ocorrência do capítulo 33 não apresentam overfulls neste log.

Os três resíduos restantes são pequenos, mas permanecem registrados; não são descritos como zero. Não há evidência visual de corte de conteúdo nas páginas correspondentes. A fonte não foi alterada para perseguir tolerância zero à custa de espaçamento ou legibilidade.

## Auditoria visual dos capítulos 38–43

Foram renderizadas e inspecionadas as páginas físicas 185–210 do PDF atual. A folha de contato foi conferida em conjunto e as páginas 195 e 210 foram ampliadas.

Resultado:
- aberturas de capítulos e hierarquia tipográfica consistentes;
- texto, fórmulas, cabeçalhos e paginação legíveis;
- tabelas dentro da largura útil;
- nenhuma sobreposição, corte de conteúdo ou elemento fora da página observado no recorte.

**Aprovado visualmente para este PDF e commit**, sem estender a aprovação a aspectos matemáticos, bibliográficos, linguísticos ou PDF/UA.

## Tabela do capítulo 40

A tabela da seção 40.5 foi inspecionada na página física 195 (página impressa 177). As três colunas estão dentro da mancha; os rótulos longos quebram em linhas, sem colisão nem corte. A nota abaixo da tabela está legível. A tabela preserva expressamente que a identificação da colagem geométrica original C15 continua aberta. Aprovada visualmente no build 232.

## Página 210 e ressalvas científicas

A tabela de estado epistemológico do capítulo 43 foi ampliada na página física 210. A tabela cabe na página e mantém a distinção entre resultados registrados e o que ainda não foi estabelecido. A conclusão preserva que a torção da colagem geométrica original C15 permanece em aberto, AH.854 não é homologada como auditoria completa e AH.886 mantém escopo restrito.

## Conclusão

Build 232 valida a segunda correção dos caminhos, confirma a bibliografia compilada e permite transferir a aprovação visual do recorte 38–43 para este PDF/commit. O Volume I continua sendo prova de trabalho: acessibilidade PDF/UA, curadoria integral do índice remissivo, revisão editorial final e as pendências bibliográficas indicadas ainda não estão concluídas.
