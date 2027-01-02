# Auditoria técnica do build 218 — Volume I (02/01/2027)

## Identificação e resultado da CI

- Run: `53261167576`, build 218.
- Commit compilado: `715eef6c5714ebc4ab2d764fd49f443b608c7edb`.
- Job: `164940297683`.
- Resultado: **success**; todas as etapas terminaram, incluindo compilação mestre, smoke tests, conversão/renderização RI, validação de PDF/fontes, verificação de referências/citações e upload.
- Artefato: `18451240600`, `volume-I-latex-proof`.
- PDF: 213 páginas, 468 × 684 pt (6.5 × 9.5 in), 647.543 bytes.
- Metadados PDF: `Tagged: no`.

## Bibliografia, .bbl, .blg e .log

- `.blg` confirma que BibTeX leu `references.bib` com `abbrvnat.bst`, processou 19 entradas e registrou `warning$ -- 0`.
- `.bbl` contém 19 `\\bibitem`.
- O `.log` não contém referências cruzadas indefinidas nem citações indefinidas; a etapa dedicada de CI terminou com sucesso.
- `.fls` e `.log` confirmam geração de `main.idx` e leitura de `main.ind`; MakeIndex participou da compilação.
- Há avisos de substituição de tamanho para a fonte matemática RSFS e avisos do hyperref sobre tokens não permitidos em strings de bookmarks. Não são falhas fatais, mas permanecem pendências tipográficas/metadata a avaliar.
- O build 218 é anterior às correções bibliográficas em lote dos commits posteriores. Portanto, não valida o ano 1975/chave `Birman1975`, os novos DOI/campos de Alexander/Fox/Milnor, o DOI de Washington ou os campos corrigidos de Quillen. No `.bbl` deste build ainda aparece `Birman(1974)`/`Birman1974`, e a entrada Queffelec aparece com Hoel.

## Overfulls identificados no main.log

| Arquivo/capítulo | Linhas | Excesso | Observação |
|---|---:|---:|---|
| Cap. 21 | 14 | 0,31857 pt | Residual mínimo. |
| Cap. 30 | 179–182 | 34,73915 pt | Caminho do registro AH.886. Reduzido de 298,28241 pt, mas ainda excede a linha. |
| Cap. 31 | 100–107 | 33,72751 pt | Caminho de proveniência. Reduzido de 195,4948 pt. |
| Cap. 33 | 6–12 | 30,94524 pt | Caminho de proveniência. Reduzido de 201,2939 pt. |
| Cap. 33 | 154–159 | 186,49155 pt | Caminho principal de proveniência; continua severo. |
| Cap. 34 | 6–12 | 26,70218 pt | Caminho de proveniência. Reduzido de 179,80464 pt. |
| Cap. 41 | 48–59 | 1,30823 pt | Residual pequeno, mas registrado. |

O Capítulo 32 não apresentou overfull na região do caminho no build 218; aparecem apenas underfulls nessa passagem. Underfulls adicionais em alinhamentos e parágrafos não foram tratados como cortes sem evidência visual.

## Correções posteriores já aplicadas

Após inspecionar o log, foram substituídos os segmentos `\\texttt` rígidos por `\\path` nas fontes dos capítulos 30, 31, 32, 33 e 34. Os commits sequenciais são:
- `352062c9` — cap. 30;
- `d2b0c753` — cap. 31;
- `883ae100` — cap. 32;
- `bf4df25f` — cap. 33, incluindo a ocorrência de 186,49155 pt;
- `274aa126` — cap. 34.

A nova compilação deve medir novamente todos os overfulls; nenhuma redução foi presumida.

## Tabela do capítulo 40

Inspeção ampliada da página física 195 (página impressa 177): a tabela comparativa `tabularx` cabe na largura útil, as três colunas estão legíveis, as linhas longas quebram naturalmente e não há sobreposição ou corte observado. **Aprovada visualmente neste PDF/commit.**

## Conclusão técnica

O build 218 é uma prova tecnicamente compilada e visualmente inspecionada, não uma edição pronta. A aprovação visual dos capítulos 38–43 está registrada em relatório separado. A nova compilação é obrigatória após as correções bibliográficas e de proveniência. A torção da colagem geométrica original C15 permanece em aberto; este build não altera essa conclusão.
