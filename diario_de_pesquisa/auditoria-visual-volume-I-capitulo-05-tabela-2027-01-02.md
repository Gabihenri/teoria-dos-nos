# Auditoria visual dedicada — Volume I, Capítulo 5: tabela de invariantes (02/01/2027)

## Objeto e evidência

- Objeto: tabela comparativa do nó trivial, enlace de Hopf positivo e enlace trivial de duas componentes.
- Evidência: artefato LaTeX `volume-I-latex-proof`, CI `53237861428`, artefato `18440572974`.
- Arquivo inspecionado: `latex/volume-I/ch05-table-context-smoke.pdf` (4 páginas), renderizado para inspeção visual; a tabela aparece na página 3 do PDF de teste.
- Escopo: composição tipográfica da tabela no contexto de capítulo; não é aprovação matemática dos invariantes nem liberação editorial do capítulo.

## Critérios

1. Legibilidade dos cabeçalhos e entradas.
2. Distribuição horizontal e largura relativa das colunas.
3. Quebras de linha e alturas das linhas.
4. Ausência de cortes, colisões e sobreposições.
5. Coerência da legenda e da numeração no contexto de teste.

## Resultado

**CORRIGIR — não integrar ao documento mestre nesta forma.**

- Os cabeçalhos e os valores permanecem legíveis e não há sobreposição/corte aparente.
- A coluna “Polynomial invariants” fica comprimida; as expressões de Alexander/Jones quebram em muitas linhas e tornam a leitura da comparação lenta.
- As alturas das três linhas ficam muito diferentes, com a última entrada ocupando espaço vertical excessivo.
- A legenda e a numeração são geradas, mas o teste contextual usa um capítulo de teste e não demonstra integração no Capítulo 5 final.

## Correção recomendada

Reorganizar a tabela para dar mais largura à coluna de invariantes, reduzir redundância textual por meio de rótulos/linhas separadas dentro das células ou dividir a comparação em duas tabelas compactas. Recompilar e reinspecionar o PDF contextual e o documento mestre antes de alterar o estado para APROVADO.

## Limites

Esta auditoria é exclusivamente visual. Não valida convenções de normalização de polinômios, nem substitui a revisão matemática/bibliográfica. A aprovação dos diagramas Reidemeister I original e espelhado é independente e não se transfere para esta tabela.


## Segunda inspeção — revisão tipográfica submetida à prova (02/01/2027)

A tabela-fonte foi reorganizada em duas tabelas independentes: uma para dados estruturais (componentes e número mínimo de cruzamentos) e outra para invariantes polinomiais, com colunas separadas para Alexander e Jones. A alteração remove a coluna polinomial única que causava compressão e distribui a largura por uma tabela de três colunas. O workflow LaTeX foi atualizado para marcar a revisão e solicitar nova prova. **Estado: AGUARDANDO PDF recompilado e inspeção visual**; não promover ainda de CORRIGIR para APROVADO. A aprovação matemática das convenções de normalização continua fora do escopo desta auditoria.


## Reinspeção do PDF contextual — 02/01/2027

Artefato `volume-I-latex-proof` da execução `53243781345`, arquivo `latex/volume-I/ch05-table-context-smoke.pdf` (4 páginas). A página 3 foi inspecionada em imagem renderizada a 120 dpi. As duas tabelas aparecem completas, com regras horizontais e colunas distinguíveis; a coluna de invariantes polinomiais já não está comprimida. A expressão de Alexander do unlink ocupa duas linhas dentro da célula, sem invadir colunas vizinhas; a linha do objeto também quebra de modo legível. Não foram observados cortes, sobreposições ou colisões. A página 4 contém a continuação textual, sem artefatos visuais relevantes. **Resultado da tabela revisada: APROVADO visualmente no teste contextual.**

Limite: o teste contextual usa um invólucro de capítulo para inspeção e não demonstra que o conteúdo já foi integrado ao `main.tex`. A aprovação visual não substitui a revisão matemática das convenções de normalização nem a auditoria do capítulo completo. O PDF principal e a etapa de upload do artefato ainda devem ser confirmados como concluídos.
