# Auditoria visual — Volume I, capítulos 5 e 6 (2027-01-02)

## Artefato e reprodutibilidade

- Repositório: `Gabihenri/teoria-dos-nos`, branch `main`.
- Workflow preservado: `.github/workflows/latex-volume-I-proof.yml`.
- Execução inspecionada: CI `53245557399`, conclusão `success`, commit `3e4a7cee2649af8c11c9c5d4e581a8fb4d`.
- Artefato: `volume-I-latex-proof`, ID `18444054583`, SHA-256 `03b4efbf47faee1cb0cc66dd20fdc1db4e3684316af4193f7787dfbac0a82717`.
- PDF mestre: 40 páginas, formato 6.5 × 9.5 in; fontes listadas por `pdffonts` estão incorporadas.
- A execução acima precede a checagem de referências/menções `??` adicionada ao workflow no commit `274678d`. A compilação mais recente após o ajuste de paginação (commit `1b116fb`, CI `53245767289`) estava em andamento no momento desta anotação; portanto, a aprovação visual final da paginação corrigida depende da reinspeção do novo artefato.

## Inventário e critérios

Itens inspecionados: hierarquia de títulos, quebras de página, cabeçalhos/rodapés, fórmulas, tabelas comparativas, referências e índice.

Critérios: ausência de cortes e sobreposições; legibilidade em escala de página; consistência de margens e hierarquia; tabelas dentro da mancha; nenhuma referência visualmente truncada.

## Resultado por seção

### Capítulo 5 — páginas PDF 29–34

- Abertura do capítulo em página ímpar; título e seção 5.1 com hierarquia clara.
- Fórmulas nas seções 5.2–5.3 legíveis; símbolos e expoentes sem cortes aparentes.
- Tabelas estrutural e polinomial na página PDF 33 dentro da mancha, sem colisão de colunas ou transbordamento visível.
- Continuação e notas finais na página 34 com cabeçalho e paginação consistentes.

**Classificação visual: APROVADO** para a composição observada neste artefato. Isso não equivale a aprovação matemática integral nem à liberação editorial do capítulo.

### Capítulo 6 — páginas PDF 35–38

- Abertura, seções 6.1–6.7 e expressões algébricas visíveis sem cortes ou sobreposições.
- Tabela de comparação na página PDF 37 permanece dentro da mancha e as três colunas são legíveis.
- Foi identificado um defeito de composição na página PDF 38: uma linha isolada de continuação das notas bibliográficas no topo da página, separada do parágrafo precedente.
- Correção aplicada no fonte por `\\Needspace{5\\baselineskip}` antes da seção “Bibliographic notes”, commit `1b116fbee668d06bfcc4b29c6d9ab74a47d3200e`.

**Classificação visual do artefato anterior: CORRIGIR.** A correção foi gravada, mas aguarda a conclusão da CI `53245767289` e reinspeção do PDF atualizado antes de eventual reclassificação.

### Bibliografia e índice — páginas PDF 39–40

- Bibliografia começa em página própria; entradas numeradas, alinhamento consistente e sem sobreposição visível.
- Índice começa em página própria; entradas e números de página legíveis.

**Classificação visual: APROVADO** para a composição observada neste artefato.

## Referências e integridade textual

- A extração de texto de `main.pdf` localizou os capítulos 5 e 6, “Bibliography” e “Index”.
- Não foram encontrados tokens literais `??` na extração de texto.
- A inspeção visual não substitui a checagem automatizada do log. A nova etapa “Check master log for unresolved references and citations” foi incorporada ao workflow no commit `274678dacbc4bc0d2029a2f40b8b41e304b00e1d`.

## Limites

Esta auditoria avalia somente composição visual do PDF observado. Não certifica a validade matemática das provas, a exatidão independente de todos os polinômios, completude bibliográfica, acessibilidade PDF/UA ou prontidão para submissão. O PDF reporta “Tagged: no”; conformidade PDF/UA não está demonstrada.

## Próxima verificação

Após a conclusão da CI `53245767289`, baixar o artefato correspondente ao commit `1b116fbe`, confirmar que o parágrafo de 6.7 não deixa linha órfã, rever as páginas 35–39 e verificar os avisos de referências/citações no log. Atualizar esta auditoria com o resultado da reinspeção.
